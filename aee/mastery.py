"""Saving answers and keeping each student's BKT estimates up to date."""
import time

from . import bkt, fit, start
from .models import Attempt, Mastery, db


def get_p_known(user_id: str, skill_id: str) -> float:
    row = db.session.get(Mastery, (user_id, skill_id))
    return row.p_known if row else start.start_for(user_id, fit.params_for(skill_id))


def seconds_since(shown_at) -> int | None:
    """Seconds from when a question was shown (a hidden form field) to now; None if missing or odd."""
    try:
        s = int(time.time() - float(shown_at))
    except (TypeError, ValueError):
        return None
    return s if 0 <= s <= 3600 else None


def record_attempt(user_id: str, module: str, skill_id: str, item_id: str, correct: bool,
                   params: bkt.BKTParams | None = None, choice: str | None = None,
                   seconds: int | None = None, hints: int | None = None) -> Mastery:
    """Save one answer and update the student's mastery estimate for that skill.

    Before updating, it stores what BKT predicted for this answer, so the stats
    page can measure how accurate the model is on AEE's own students.
    Both writes happen in one transaction: either both are saved or neither is.
    """
    if params is None:
        params = fit.params_for(skill_id)
    try:
        row = db.session.get(Mastery, (user_id, skill_id))
        new_skill = row is None
        if new_skill:
            row = Mastery(user_id=user_id, skill_id=skill_id, p_known=start.start_for(user_id, params), attempts=0)
            db.session.add(row)
        p_before = row.p_known
        predicted = p_before * (1 - params.slip) + (1 - p_before) * params.guess
        db.session.add(Attempt(user_id=user_id, module=module, skill_id=skill_id, item_id=item_id,
                               correct=correct, choice=choice, seconds=seconds, hints=hints,
                               predicted=predicted, p_before=p_before))
        row.p_known = bkt.update(row.p_known, correct, params)
        row.attempts += 1
        db.session.commit()
        if new_skill:
            start.forget(user_id)  # a new first try changes where the next new idea starts
        if p_before < bkt.MASTERY_THRESHOLD <= row.p_known:
            from . import pace
            pace._cache.pop(user_id, None)  # a new solid idea is new pace evidence: recompute next time
        return row
    except Exception:
        db.session.rollback()
        raise


def recently_seen_items(user_id: str, module: str, limit: int = 50) -> list[str]:
    rows = (Attempt.query.filter_by(user_id=user_id, module=module)
            .order_by(Attempt.created_at.desc(), Attempt.id.desc()).limit(limit).all())
    return [r.item_id for r in rows]
