"""Quick questions and the review scheduler, shared by Daily review, Test countdown and Share.

Scheduler: BKT says how likely a student knows each idea, but not when they'll
forget it. So for choosing what to review, each practiced idea gets a priority:

    priority = (1 - p_known) + 0.5 * staleness

where staleness grows from 0 to 1 over the week since it was last practiced.
Weak ideas come first; strong ideas come back once they've gone a while
without practice. That's spaced review on top of BKT.

Quick questions: one multiple-choice question for any AP skill or any key idea
from uploaded notes. Questions about notes are written by Claude from the
student's own material, checked, and saved so they're reused.
"""
import random
from datetime import datetime, timezone

from . import ap, bkt, fit, questions
from .ai import AIUnavailable, ask_json
from .governance import review
from .mastery import get_p_known, recently_seen_items
from .models import GeneratedQuestion, Mastery, TutorSession, db

DAILY_SIZE = 5


def skill_label(skill_id: str) -> tuple[str, str] | None:
    """(idea name, where it's from) for a skill that can be practiced with quick questions."""
    parts = skill_id.split(".")
    if parts[0] == "tutor" and len(parts) == 3 and parts[1].isdigit():
        s = db.session.get(TutorSession, int(parts[1]))
        if s:
            name = next((c["name"] for c in s.concepts if c["key"] == parts[2]), None)
            if name:
                return name, s.title
        return None
    if parts[0] in ap.subjects():
        name = dict(ap.skills_for(parts[0])).get(skill_id)
        return (name, ap.subjects()[parts[0]]["name"]) if name else None
    return None


def staleness(updated_at) -> float:
    if updated_at is None:
        return 0.3
    if updated_at.tzinfo is None:
        updated_at = updated_at.replace(tzinfo=timezone.utc)
    days = (datetime.now(timezone.utc) - updated_at).total_seconds() / 86400
    return max(0.0, min(days / 7, 1.0))


FADE_DAYS = 7


def is_fading(p_known: float, updated_at) -> bool:
    """Solid, but not practiced for a week or more.

    Round 3 study (research/round3.py): after a long gap, students did 3 to 9 points
    worse than the model expected in all five datasets, so solid ideas need a check-in.
    """
    return p_known >= bkt.MASTERY_THRESHOLD and staleness(updated_at) >= 1.0 and updated_at is not None


def priority(p_known: float, updated_at) -> float:
    return (1 - p_known) + 0.5 * staleness(updated_at) + (0.15 if is_fading(p_known, updated_at) else 0.0)


def plan(user_id: str, skill_ids: list[str] | None = None, size: int = DAILY_SIZE) -> list[str]:
    """The skills to review now, most urgent first.

    With skill_ids (a test's coverage), untouched ideas are included too, since
    they'll be on the test. Without (daily review), only ideas already practiced.
    """
    rows = {m.skill_id: m for m in Mastery.query.filter_by(user_id=user_id).all()}
    candidates = skill_ids if skill_ids is not None else [k for k, m in rows.items() if m.attempts > 0]
    scored = []
    for sid in candidates:
        if skill_label(sid) is None:
            continue
        m = rows.get(sid)
        p = m.p_known if m else fit.params_for(sid).init
        scored.append((priority(p, m.updated_at if m else None), random.random(), sid))
    scored.sort(reverse=True)
    return [sid for _, _, sid in scored[:size]]


QUIZ_SYSTEM = (
    "You write one multiple-choice question that checks understanding of a single key idea from a "
    "student's own study material. Stay within what the material teaches, at the same level. Ask about "
    "meaning or application, not word-for-word recall."
)


def notes_question(s: TutorSession, key: str, avoid: set[str], user_id: str | None = None) -> GeneratedQuestion:
    """A saved question about one idea from uploaded notes, or a new one written now."""
    skill_id = f"tutor.{s.id}.{key}"
    subject = f"tutor:{s.id}"
    saved = GeneratedQuestion.query.filter_by(subject=subject, skill_id=skill_id, verified=True).all()
    fresh = [q for q in saved if f"gen{q.id}" not in avoid]
    if fresh:
        from . import difficulty
        return difficulty.pick(fresh, lambda o: f"gen{o.id}", user_id, skill_id)
    name = next(c["name"] for c in s.concepts if c["key"] == key)
    already = "\n".join(f"- {q.prompt}" for q in saved[-8:])
    avoid_note = (f"\n\nQuestions already written on this idea. Write one that tests a DIFFERENT aspect or "
                  f"situation, not a reworded version:\n{already}") if already else ""
    q = questions.write(QUIZ_SYSTEM, f"Key idea: {name}\n\nMaterial:\n{s.source_text[:12000]}{avoid_note}",
                        where="notes_question")
    row = GeneratedQuestion(subject=subject, skill_id=skill_id, **q)
    db.session.add(row)
    db.session.commit()
    return row


def quick_question(user_id: str | None, skill_id: str) -> dict:
    """One multiple-choice question for this skill. Raises AIUnavailable if one can't be made."""
    label = skill_label(skill_id)
    if label is None:
        raise AIUnavailable("Unknown skill")
    name, where = label
    avoid = set(recently_seen_items(user_id, "review", limit=100)) if user_id else set()
    parts = skill_id.split(".")
    if parts[0] == "tutor":
        s = db.session.get(TutorSession, int(parts[1]))
        q = notes_question(s, parts[2], avoid, user_id)
        from . import difficulty
        return {"item_id": f"gen{q.id}", "skill_id": skill_id, "skill_name": name, "where": where,
                "prompt": q.prompt, "choices": q.choices, "challenge": difficulty.is_challenge(f"gen{q.id}")}
    q = ap.next_question(user_id, parts[0], skill_id) if user_id else None
    return {**q, "where": where}


def grade(item_id: str, choice: str) -> dict | None:
    """The question with its answer, and whether this choice was right."""
    q = ap.lookup(item_id)
    if q is None:
        return None
    return {**q, "correct": choice == q["correct_answer"]}


def readiness(user_id: str, skill_ids: list[str]) -> float:
    """Average estimate across everything a test covers; untouched ideas count at the starting value."""
    if not skill_ids:
        return 0.0
    return sum(get_p_known(user_id, s) for s in skill_ids) / len(skill_ids)


def has_fresh(user_id: str, skill_id: str) -> bool:
    """Is there a saved question on this idea the student hasn't seen recently? (No AI needed.)"""
    parts = skill_id.split(".")
    if parts[0] == "tutor" and len(parts) == 3:
        avoid = set(recently_seen_items(user_id, "review", limit=100))
        saved = GeneratedQuestion.query.filter_by(subject=f"tutor:{parts[1]}", skill_id=skill_id, verified=True).all()
        return any(f"gen{q.id}" not in avoid for q in saved)
    return ap.has_fresh(user_id, parts[0], skill_id)
