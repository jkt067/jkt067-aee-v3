"""Coaching rules from the teaching studies (research/teaching_studies.py, ASSISTments 2009).

- Stuck: once a student has missed 3 questions on an idea without getting solid,
  their chance of getting there by just answering more falls to about 50% (and
  keeps falling), and the ones who do still need a median of 5 more questions. So at 3 misses the app stops drilling
  and switches to teaching: worked solutions of what they missed, the tutor, or
  explaining it back.
- Bursts: most of the improvement on an idea comes in the first 3-4 questions,
  then it flattens. So AP practice moves to another unit after 4 in a row and
  comes back later, instead of grinding one unit.

No AI calls here: everything uses saved questions, explanations and answers.
"""
import time
from datetime import datetime, timezone

from . import bkt
from .models import Attempt, Mastery, db

STUCK_MISSES = 3
BURST = 4
QUIZ_MODULES = ("ap", "review")


def _as_utc(dt):
    return dt.replace(tzinfo=timezone.utc) if dt is not None and dt.tzinfo is None else dt


def misses_without_progress(user_id: str, skill_id: str) -> int:
    """Wrong answers on this idea since the student was last solid on it (or last switched approach)."""
    m = db.session.get(Mastery, (user_id, skill_id))
    reset_at = _as_utc(m.stuck_reset_at) if m is not None else None
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.skill_id == skill_id,
                                 Attempt.module.in_(QUIZ_MODULES))
            .order_by(Attempt.created_at, Attempt.id).all())
    misses = 0
    for a in rows:
        if reset_at is not None and _as_utc(a.created_at) <= reset_at:
            continue
        if a.p_before is not None and a.p_before >= bkt.MASTERY_THRESHOLD:
            misses = 0  # was solid here: start counting again
        if not a.correct:
            misses += 1
    return misses


def is_stuck(user_id: str, skill_id: str) -> bool:
    m = db.session.get(Mastery, (user_id, skill_id))
    if m is not None and m.p_known >= bkt.MASTERY_THRESHOLD:
        return False
    return misses_without_progress(user_id, skill_id) >= STUCK_MISSES


def missed_questions(user_id: str, skill_id: str, limit: int = 3) -> list[dict]:
    """The student's most recent wrong answers on this idea, with the worked solution for each."""
    from . import ap
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.skill_id == skill_id,
                                 Attempt.module.in_(QUIZ_MODULES), Attempt.correct.is_(False))
            .order_by(Attempt.created_at.desc(), Attempt.id.desc()).limit(limit * 3).all())
    out, seen = [], set()
    for a in rows:
        if a.item_id in seen:
            continue
        seen.add(a.item_id)
        q = ap.lookup(a.item_id)
        if q:
            out.append({**q, "picked": a.choice})
        if len(out) == limit:
            break
    return out


def reset(user_id: str, skill_id: str):
    """The student switched approach: count misses fresh from here."""
    m = db.session.get(Mastery, (user_id, skill_id))
    if m is not None:
        m.stuck_reset_at = datetime.now(timezone.utc)
        db.session.commit()


SNOOZE_SECONDS = 30 * 60


def snooze(skill_id: str):
    """'Move on and come back later': keep this idea out of AP practice for a while."""
    from flask import session
    now = time.time()
    s = {k: t for k, t in session.get("snoozed", {}).items() if now - t < SNOOZE_SECONDS}
    s[skill_id] = now
    session["snoozed"] = s


def snoozed() -> frozenset:
    from flask import session
    now = time.time()
    return frozenset(k for k, t in session.get("snoozed", {}).items() if now - t < SNOOZE_SECONDS)


def same_skill_streak(user_id: str, module: str, skill_prefix: str) -> tuple[str | None, int]:
    """The skill of the last few answers in this module/subject, and how many in a row were on it."""
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.module == module,
                                 Attempt.skill_id.like(f"{skill_prefix}%"))
            .order_by(Attempt.created_at.desc(), Attempt.id.desc()).limit(BURST).all())
    if not rows:
        return None, 0
    first = rows[0].skill_id
    n = 0
    for a in rows:
        if a.skill_id != first:
            break
        n += 1
    return first, n
