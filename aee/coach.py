"""Coaching rules from the teaching studies (research/teaching_studies.py, ASSISTments 2009).

- Stuck: once a student has missed 3 questions on an idea without getting solid,
  their chance of getting there by just answering more falls to about 50% (and
  keeps falling), and the ones who do still need a median of 5 more questions. So at 3 misses the app stops drilling
  and switches to teaching: worked solutions of what they missed, the tutor, or
  explaining it back.
- Bursts: most of the improvement on an idea comes in the first 3-4 questions,
  then it flattens. So AP practice moves to another unit after 4 in a row and
  comes back later, instead of grinding one unit.

- Prerequisites (research/cross_dataset.py, 4 datasets, 26,000 students): students
  who had mastered the idea that usually comes first got the next idea right on the
  first try 7 to 22 points more often, beyond their general ability, in every
  dataset. So when a student is stuck, the app points to the earlier idea they're
  shakiest on.
- Second tries: in all four datasets the biggest drop in errors on an idea comes
  between the first and second question. So after a miss, the app offers a similar
  question right away, when it has one saved.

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
    if misses_without_progress(user_id, skill_id) < STUCK_MISSES:
        return False
    # Replaying real students showed the card firing on students who were improving, or right after
    # a correct answer (alternating right/wrong). So it also needs the last two answers to be misses.
    recent = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.skill_id == skill_id,
                                   Attempt.module.in_(QUIZ_MODULES))
              .order_by(Attempt.created_at.desc(), Attempt.id.desc()).limit(2).all())
    return len(recent) == 2 and not any(a.correct for a in recent)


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
            .order_by(Attempt.created_at.desc(), Attempt.id.desc()).limit(8).all())
    if not rows:
        return None, 0
    first = rows[0].skill_id
    n = 0
    for a in rows:
        if a.skill_id != first:
            break
        n += 1
    return first, n


def earlier_ideas(skill_id: str, user_id: str) -> list[tuple[str, str, str]]:
    """(skill_id, name, practice url) for ideas that come before this one, nearest first.

    Notes: the key ideas are listed foundation-first. AP: units in course order.
    """
    from flask import url_for

    from . import ap
    from .models import TutorSession
    parts = skill_id.split(".")
    if parts[0] == "tutor" and len(parts) == 3 and parts[1].isdigit():
        s = db.session.get(TutorSession, int(parts[1]))
        if s is None or s.user_id != user_id:
            return []
        keys = [c["key"] for c in s.concepts]
        if parts[2] not in keys:
            return []
        i = keys.index(parts[2])
        return [(f"tutor.{s.id}.{c['key']}", c["name"], url_for("tutor.chat", session_id=s.id, review=c["key"]) + "#latest")
                for c in reversed(s.concepts[:i])]
    subject = parts[0]
    if ap.bank().get(subject):  # hand-written subjects are organized by numbered course units
        units = ap.skills_for(subject)
        ids = [u for u, _ in units]
        if skill_id not in ids:
            return []
        i = ids.index(skill_id)
        return [(u, n, url_for("ap.practice", subject_id=subject, skill=u)) for u, n in reversed(units[:i])]
    return []


def step_back(user_id: str, skill_id: str) -> dict | None:
    """The earlier idea the student is shakiest on (not yet solid), or None."""
    from .mastery import get_p_known
    best = None
    for sid, name, url in earlier_ideas(skill_id, user_id)[:4]:
        p = get_p_known(user_id, sid)
        if p < bkt.MASTERY_THRESHOLD and (best is None or p < best["p"]):
            best = {"skill_id": sid, "name": name, "url": url, "p": p}
    return best
