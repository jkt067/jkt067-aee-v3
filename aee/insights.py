"""Where the app falls short: numbers from real students' answers, for the founder's stats page.

Everything here is aggregated across students. Nothing reads an individual
student's chat; tutor drop-off is counted from message counts only.
"""
from collections import Counter, defaultdict
from statistics import median

from .models import Attempt, SkillParams, TutorMessage, TutorSession, db

GRADED = ("ap", "review", "olympiad")  # clean question-and-answer evidence
MIN_N = 5


def _real(q, col):
    return q.filter(~col.like("smoke-%"), ~col.like("demo-%"))


def auc(pred, y) -> float | None:
    """Area under the ROC curve: chance a right answer got a higher prediction than a wrong one."""
    pos = [p for p, r in zip(pred, y) if r]
    neg = [p for p, r in zip(pred, y) if not r]
    if not pos or not neg:
        return None
    ranked = sorted([(p, 1) for p in pos] + [(p, 0) for p in neg])
    rank_sum, i = 0.0, 0
    while i < len(ranked):  # average ranks for ties
        j = i
        while j < len(ranked) and ranked[j][0] == ranked[i][0]:
            j += 1
        avg = (i + j + 1) / 2
        rank_sum += avg * sum(1 for k in range(i, j) if ranked[k][1])
        i = j
    return (rank_sum - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def model_accuracy() -> dict:
    rows = _real(Attempt.query.filter(Attempt.module.in_(GRADED), Attempt.predicted.isnot(None)),
                 Attempt.user_id).all()
    pred = [a.predicted for a in rows]
    y = [bool(a.correct) for a in rows]
    out = {"answers": len(rows), "auc": auc(pred, y) if len(rows) >= 30 else None, "bins": []}
    for lo, hi, label in ((0, .5, "under 50%"), (.5, .7, "50–70%"), (.7, .85, "70–85%"), (.85, 1.01, "85% or more")):
        sel = [r for p, r in zip(pred, y) if lo <= p < hi]
        if len(sel) >= MIN_N:
            out["bins"].append({"label": label, "n": len(sel), "right": sum(sel) / len(sel),
                                "said": sum(p for p in pred if lo <= p < hi) / len(sel)})
    mastered = [bool(a.correct) for a in rows if a.p_before is not None and a.p_before >= 0.95]
    out["mastered"] = {"n": len(mastered), "right": sum(mastered) / len(mastered)} if len(mastered) >= MIN_N else None
    out["fitted"] = SkillParams.query.order_by(SkillParams.answers.desc()).all()
    return out


def _question_text(item_id):
    from . import ap
    q = ap.lookup(item_id)
    return q


def question_problems(limit: int = 12) -> list[dict]:
    """Questions whose answers look off: too hard, a trap answer, or missed by students who know the skill."""
    rows = _real(Attempt.query.filter(Attempt.module.in_(("ap", "review"))), Attempt.user_id).all()
    by_item = defaultdict(list)
    for a in rows:
        by_item[a.item_id].append(a)
    found = []
    for item, atts in by_item.items():
        if len(atts) < MIN_N:
            continue
        right = sum(a.correct for a in atts) / len(atts)
        wrong_picks = Counter(a.choice for a in atts if not a.correct and a.choice)
        top, top_n = (wrong_picks.most_common(1)[0] if wrong_picks else (None, 0))
        strong = [a for a in atts if a.p_before is not None and a.p_before >= 0.8]
        strong_right = sum(a.correct for a in strong) / len(strong) if len(strong) >= 4 else None
        secs = [a.seconds for a in atts if a.seconds is not None]
        reasons = []
        if strong_right is not None and strong_right < 0.5:
            reasons.append(f"students who know this skill got it right only {strong_right:.0%} of the time: check the answer key")
        if top and top_n / len(atts) >= 0.4:
            reasons.append(f"{top_n / len(atts):.0%} picked {top}: a shared misconception the tutor should address")
        if right < 0.35:
            reasons.append(f"only {right:.0%} right overall")
        if secs and len(secs) >= MIN_N and median(secs) >= 150:
            reasons.append(f"slow: median {median(secs) // 60:.0f} min {median(secs) % 60:.0f} s")
        if reasons:
            q = _question_text(item) or {}
            found.append({"item": item, "n": len(atts), "right": right, "reasons": reasons,
                          "prompt": q.get("prompt", item), "key": q.get("correct_answer"),
                          "why_top": (q.get("why_wrong") or {}).get(top) if top else None, "top": top,
                          "score": (1 - right) + (1 if strong_right is not None and strong_right < 0.5 else 0)})
    return sorted(found, key=lambda f: f["score"], reverse=True)[:limit]


def tutor_dropoff() -> dict:
    """How many student messages a tutor chat gets before the student stops (counts only, no content)."""
    sessions = _real(TutorSession.query, TutorSession.user_id).filter(TutorSession.shared_from.is_(None)).all()
    if not sessions:
        return {"chats": 0}
    counts = dict(db.session.query(TutorMessage.session_id, db.func.count(TutorMessage.id))
                  .filter(TutorMessage.role == "user",
                          TutorMessage.session_id.in_([s.id for s in sessions]))
                  .group_by(TutorMessage.session_id).all())
    turns = [counts.get(s.id, 0) for s in sessions]
    buckets = [("never replied", lambda t: t == 0), ("1–2 messages", lambda t: 1 <= t <= 2),
               ("3–5", lambda t: 3 <= t <= 5), ("6–10", lambda t: 6 <= t <= 10), ("more than 10", lambda t: t > 10)]
    return {"chats": len(turns), "median": median(turns),
            "buckets": [(label, sum(1 for t in turns if f(t))) for label, f in buckets]}


def answer_timing() -> dict:
    rows = _real(Attempt.query.filter(Attempt.seconds.isnot(None), Attempt.module.in_(GRADED)), Attempt.user_id).all()
    if len(rows) < MIN_N:
        return {}
    fast = [a for a in rows if a.seconds < 8]
    return {"median": median(a.seconds for a in rows), "n": len(rows),
            "fast_share": len(fast) / len(rows),
            "fast_right": sum(a.correct for a in fast) / len(fast) if fast else None}
