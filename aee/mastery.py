"""Saving answers and keeping each student's BKT estimates up to date."""
from . import bkt
from .models import Attempt, Mastery, db


def get_p_known(user_id: str, skill_id: str) -> float:
    row = db.session.get(Mastery, (user_id, skill_id))
    return row.p_known if row else bkt.DEFAULT.init


def record_attempt(user_id: str, module: str, skill_id: str, item_id: str, correct: bool,
                   params: bkt.BKTParams = bkt.DEFAULT) -> Mastery:
    """Save one answer and update the student's mastery estimate for that skill.

    Both writes happen in one transaction: either both are saved or neither is.
    """
    try:
        db.session.add(Attempt(user_id=user_id, module=module, skill_id=skill_id,
                               item_id=item_id, correct=correct))
        row = db.session.get(Mastery, (user_id, skill_id))
        if row is None:
            row = Mastery(user_id=user_id, skill_id=skill_id, p_known=params.init, attempts=0)
            db.session.add(row)
        row.p_known = bkt.update(row.p_known, correct, params)
        row.attempts += 1
        db.session.commit()
        return row
    except Exception:
        db.session.rollback()
        raise


def recently_seen_items(user_id: str, module: str, limit: int = 50) -> list[str]:
    rows = (Attempt.query.filter_by(user_id=user_id, module=module)
            .order_by(Attempt.created_at.desc(), Attempt.id.desc()).limit(limit).all())
    return [r.item_id for r in rows]
