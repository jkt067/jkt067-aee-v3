"""The student's own view of the model: why each mastery number is what it is, and how they learn.

Most tutoring apps show a score and hide the reasoning. AEE shows students the
evidence behind every mastery bar (each answer and how much it moved the
estimate, in plain words), and a "How you learn" page built from their own
answers. Research calls this an open learner model (Bull & Kay); it's meant to
help students judge their own understanding, not just watch a number.

No AI calls: everything comes from saved answers.
"""
from collections import defaultdict
from statistics import median

from . import bkt, fit
from .models import Attempt, Mastery, db

QUIZ = ("ap", "review", "olympiad", "tutor", "explain")
FAST_SECONDS = 8


def why(a: Attempt, before: float, after: float) -> str:
    if a.module == "tutor":
        source = "From your answer in the tutor chat. "
    elif a.module == "explain":
        source = "From explaining it in your own words. "
    else:
        source = ""
    if a.correct and after - before >= 0.12:
        return source + "A right answer when the app wasn't sure you knew this is strong evidence, so it moved up a lot."
    if a.correct:
        return source + "This confirms what the app already thought, so it moved up a little."
    if before >= 0.8:
        return source + ("You'd looked solid here, so the app treats this partly as a slip. Everyone slips "
                         "on things they know, about 1 time in 7 in studies of real students.")
    return source + "A miss lowers the estimate. Its size depends on how sure the app already was."


def evidence(user_id: str, skill_id: str, limit: int = 30) -> dict:
    """Every answer on this idea, oldest first, with how it moved the estimate and why."""
    from . import ap
    params = fit.params_for(skill_id)
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.skill_id == skill_id,
                                 Attempt.module.in_(QUIZ))
            .order_by(Attempt.created_at, Attempt.id).all())
    items = []
    p = params.init
    for a in rows:
        before = a.p_before if a.p_before is not None else p
        after = bkt.update(before, bool(a.correct), params)
        q = ap.lookup(a.item_id) if a.item_id and a.module in ("ap", "review") else None
        items.append({"when": a.created_at, "correct": bool(a.correct), "before": before, "after": after,
                      "why": why(a, before, after), "prompt": q["prompt"] if q else None,
                      "choice": a.choice, "seconds": a.seconds, "module": a.module})
        p = after
    m = db.session.get(Mastery, (user_id, skill_id))
    return {"answers": items[-limit:], "total": len(items), "now": m.p_known if m else params.init,
            "params": params, "learned": params != bkt.DEFAULT}


def profile(user_id: str) -> dict:
    """How this student learns, from their own answers."""
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.module.in_(QUIZ))
            .order_by(Attempt.created_at, Attempt.id).all())
    graded = [a for a in rows if a.module in ("ap", "review", "olympiad")]
    out = {"answers": len(rows), "graded": len(graded)}
    if not rows:
        return out
    out["right"] = sum(a.correct for a in graded) / len(graded) if graded else None

    # Fast versus careful answers
    fast = [a for a in graded if a.seconds is not None and a.seconds < FAST_SECONDS]
    slow = [a for a in graded if a.seconds is not None and a.seconds >= FAST_SECONDS]
    if len(fast) >= 5 and len(slow) >= 5:
        out["fast"] = {"n": len(fast), "right": sum(a.correct for a in fast) / len(fast),
                       "slow_right": sum(a.correct for a in slow) / len(slow)}

    # Questions it took to become solid on each idea
    by_skill = defaultdict(list)
    for a in rows:
        by_skill[a.skill_id].append(a)
    to_solid, slips, stuck_moments = [], 0, 0
    for sid, atts in by_skill.items():
        p = fit.params_for(sid)
        pk, misses = p.init, 0
        reached = None
        for i, a in enumerate(atts):
            before = a.p_before if a.p_before is not None else pk
            if before >= bkt.MASTERY_THRESHOLD and not a.correct:
                slips += 1
            if not a.correct and before < bkt.MASTERY_THRESHOLD:
                misses += 1
                if misses == 3:
                    stuck_moments += 1
            pk = bkt.update(before, bool(a.correct), p)
            if reached is None and pk >= bkt.MASTERY_THRESHOLD:
                reached = i + 1
                misses = 0
        if reached:
            to_solid.append(reached)
    from . import pace
    out["pace"] = pace.pace(user_id)
    out["ideas"] = len(by_skill)
    out["solid"] = len(to_solid)
    out["to_solid"] = median(to_solid) if to_solid else None
    out["slips"] = slips
    out["stuck_moments"] = stuck_moments

    # Mistakes fixed later
    last_wrong, fixed, opened = {}, 0, set()
    for a in graded:
        if a.module == "olympiad":
            continue
        if not a.correct:
            last_wrong[a.item_id] = True
            opened.add(a.item_id)
        elif last_wrong.pop(a.item_id, False):
            fixed += 1
    out["mistakes_fixed"] = fixed
    out["mistakes_open"] = len(last_wrong)

    # Where they're strongest
    per = defaultdict(lambda: [0, 0])
    for a in graded:
        key = {"ap": "AP practice", "review": "Your notes and reviews", "olympiad": "Olympiad"}[a.module]
        per[key][0] += a.correct
        per[key][1] += 1
    out["by_module"] = sorted(((k, r / n, n) for k, (r, n) in per.items() if n >= 3), key=lambda t: -t[1])
    return out


def status_of(p: float, tried: bool = True, updated_at=None) -> str:
    from .practice import is_fading
    if not tried:
        return "Not started"
    if updated_at is not None and is_fading(p, updated_at):
        return "Fading"
    return "Solid" if p >= bkt.MASTERY_THRESHOLD else "Getting there" if p >= 0.6 else "Needs work"


def map_nodes(user_id: str, ideas, limit: int = 10) -> list[dict]:
    """Ideas in the order they build on each other, with how each is going, for the knowledge map."""
    from flask import url_for

    from . import coach
    from .mastery import get_p_known
    rows = {m.skill_id: m for m in Mastery.query.filter_by(user_id=user_id).all() if m.attempts}
    out = []
    for sid, name in list(ideas)[:limit]:
        p = get_p_known(user_id, sid)
        m = rows.get(sid)
        out.append({"skill_id": sid, "name": name, "p": p,
                    "status": status_of(p, m is not None, m.updated_at if m else None),
                    "stuck": sid in rows and coach.is_stuck(user_id, sid),
                    "url": url_for("review.idea", skill=sid)})
    return out


def questions_for(skill_id: str) -> list[dict]:
    """Every checked question AEE has on this idea (hand-written or verified AI-written)."""
    from . import ap
    from .models import GeneratedQuestion
    parts = skill_id.split(".")
    out = []
    if parts[0] == "tutor" and len(parts) == 3:
        rows = GeneratedQuestion.query.filter_by(subject=f"tutor:{parts[1]}", skill_id=skill_id, verified=True).all()
    else:
        out = [{**p, "item_id": p["id"]} for p in ap.bank().get(parts[0], []) if p["skill_id"] == skill_id]
        rows = GeneratedQuestion.query.filter_by(subject=parts[0], skill_id=skill_id, verified=True).all()
    out += [{"item_id": f"gen{q.id}", "prompt": q.prompt, "choices": q.choices, "correct_answer": q.correct_answer,
             "explanation": q.explanation, "why_wrong": q.why_wrong or {}} for q in rows]
    return out


def answer_text(q: dict) -> str:
    """The text of the right choice, without its letter."""
    for c in q.get("choices") or []:
        if c[:1] == q.get("correct_answer"):
            return c[3:].strip()
    return q.get("correct_answer", "")


def idea_material(user_id: str, skill_id: str) -> dict:
    """For one idea: the questions this student missed (with the trap they fell for), then others."""
    qs = questions_for(skill_id)
    latest = {}
    for a in (Attempt.query.filter(Attempt.user_id == user_id, Attempt.skill_id == skill_id)
              .order_by(Attempt.created_at, Attempt.id).all()):
        if a.item_id:
            latest[a.item_id] = a
    missed, other = [], []
    for q in qs:
        a = latest.get(q["item_id"])
        item = {**q, "answer": answer_text(q)}
        if a is not None and not a.correct:
            item["picked"] = a.choice
            item["trap"] = (q.get("why_wrong") or {}).get(a.choice)
            missed.append(item)
        else:
            item["seen"] = a is not None
            other.append(item)
    other.sort(key=lambda q: not q["seen"])
    return {"missed": missed, "other": other}
