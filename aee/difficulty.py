"""How hard each question is, learned from AEE's own students, and picking the next one with it.

Round 3 study (research/round3.py): within one skill, the easiest and hardest
questions differed by about 53 points in how often students got them right, and
knowing a question's difficulty improved predictions (+0.016 and +0.061 AUC on
the two datasets with question ids). So AEE tracks each question's success rate
and climbs a ladder: an easier question right after a miss, a harder one after
two right in a row, and a "challenge" label on questions most students miss.

Until a question has real answers, its written difficulty (easy / medium / hard)
stands in: the replay of 60 real students on the live site showed the challenge
label never appeared, because no question had 10 answers from real users yet.
Real data takes over as it comes in. No AI calls.
"""
import random
import time

from .models import Attempt, db

PRIOR_N = 3                       # weight of the written difficulty, in answers
WRITTEN = {"easy": 0.8, "medium": 0.62, "hard": 0.42}   # starting success rate by written difficulty
CHALLENGE_RATE, CHALLENGE_N = 0.40, 10
_cache: dict = {}
_CACHE_SECONDS = 600


def stats() -> dict:
    now = time.time()
    if _cache.get("_at") and now - _cache["_at"] < _CACHE_SECONDS:
        return _cache["data"]
    data = {}
    try:
        rows = (db.session.query(Attempt.item_id, db.func.sum(db.case((Attempt.correct, 1), else_=0)),
                                 db.func.count(Attempt.id))
                .filter(Attempt.module.in_(("ap", "review")), ~Attempt.user_id.like("smoke-%"),
                        Attempt.item_id.isnot(None))
                .group_by(Attempt.item_id).all())
        data = {item: (int(r or 0), int(n)) for item, r, n in rows}
    except Exception:
        db.session.rollback()
    _cache.update(data=data, _at=now)
    return data


def written(item_id: str) -> str | None:
    """The difficulty the question was written at, for hand-written bank questions."""
    from . import ap  # late import: ap imports this module
    return ap.written_difficulty().get(item_id)


def rate(item_id: str) -> float:
    r, n = stats().get(item_id, (0, 0))
    prior = WRITTEN.get(written(item_id), 0.67)
    return (r + prior * PRIOR_N) / (n + PRIOR_N)


def is_challenge(item_id: str) -> str | None:
    """'data' when most real students miss it, 'written' when it's written hard and has little data yet."""
    r, n = stats().get(item_id, (0, 0))
    if n >= CHALLENGE_N:
        return "data" if r / n < CHALLENGE_RATE else None
    return "written" if written(item_id) == "hard" else None


def recent_results(user_id: str, skill_id: str, k: int = 2) -> list[bool]:
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.skill_id == skill_id,
                                 Attempt.module.in_(("ap", "review")))
            .order_by(Attempt.created_at.desc(), Attempt.id.desc()).limit(k).all())
    return [bool(a.correct) for a in rows]


def pick(options: list, item_id_of, user_id: str | None, skill_id: str):
    """Choose among unseen questions: easier after a miss, harder after two right, otherwise any."""
    if len(options) < 2 or not user_id:
        return random.choice(options)
    last = recent_results(user_id, skill_id)
    if last and not last[0]:
        return max(options, key=lambda o: (rate(item_id_of(o)), random.random()))
    if len(last) == 2 and all(last):
        return min(options, key=lambda o: (rate(item_id_of(o)), random.random()))
    return random.choice(options)
