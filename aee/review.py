"""Review my weak spots.

Pulls the student's lowest BKT estimates from every module into one list,
and links each one straight to practice on exactly that skill. Only skills
they've actually practiced count; an untouched skill isn't a weak spot yet.
"""
from datetime import datetime, timedelta, timezone

from flask import Blueprint, render_template, url_for
from flask_login import current_user, login_required

from . import ap, bkt, olympiad
from .models import Attempt, Mastery, TutorSession, db

bp = Blueprint("review", __name__, url_prefix="/review")


def describe(skill_id: str) -> dict | None:
    """Turn a skill id into a readable name, where it's from, and a link to practice it."""
    parts = skill_id.split(".")
    if parts[0] == "tutor" and len(parts) == 3 and parts[1].isdigit():
        s = db.session.get(TutorSession, int(parts[1]))
        if s is None or s.user_id != current_user.id:
            return None
        name = next((c["name"] for c in s.concepts if c["key"] == parts[2]), None)
        if name is None:
            return None
        return {"name": name, "where": s.title,
                "url": url_for("tutor.chat", session_id=s.id, review=parts[2])}
    if parts[0] == "oly" and len(parts) == 3 and parts[1] in olympiad.COMPETITIONS:
        topic = next((t for t in olympiad.topics(parts[1]) if olympiad.slug(t) == parts[2]), None)
        if topic is None:
            return None
        return {"name": topic, "where": olympiad.COMPETITIONS[parts[1]],
                "url": url_for("olympiad.practice", comp=parts[1], topic=topic)}
    subject_id = parts[0]
    if subject_id in ap.subjects():
        name = dict(ap.skills_for(subject_id)).get(skill_id)
        if name is None:
            return None
        return {"name": name, "where": ap.subjects()[subject_id]["name"],
                "url": url_for("ap.practice", subject_id=subject_id, skill=skill_id)}
    return None


def weak_spots(user_id: str, limit: int = 6) -> list[dict]:
    rows = (Mastery.query.filter(Mastery.user_id == user_id, Mastery.attempts > 0,
                                 Mastery.p_known < bkt.MASTERY_THRESHOLD)
            .order_by(Mastery.p_known.asc()).limit(limit * 3).all())
    out = []
    for r in rows:
        d = describe(r.skill_id)
        if d:
            out.append({**d, "p": r.p_known, "attempts": r.attempts})
        if len(out) == limit:
            break
    return out


def week_summary(user_id: str) -> dict:
    since = datetime.now(timezone.utc) - timedelta(days=7)
    q = Attempt.query.filter(Attempt.user_id == user_id, Attempt.created_at >= since)
    mastered = Mastery.query.filter(Mastery.user_id == user_id,
                                    Mastery.p_known >= bkt.MASTERY_THRESHOLD).count()
    return {"answers": q.count(), "correct": q.filter(Attempt.correct.is_(True)).count(), "mastered": mastered}


@bp.route("/")
@login_required
def index():
    return render_template("review.html", spots=weak_spots(current_user.id, limit=12))
