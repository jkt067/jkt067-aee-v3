"""Review my weak spots.

Pulls the student's lowest BKT estimates from every module into one list,
and links each one straight to practice on exactly that skill. Only skills
they've actually practiced count; an untouched skill isn't a weak spot yet.
"""
from datetime import datetime, timedelta, timezone  # noqa: F401

from flask import Blueprint, abort, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from . import ap, bkt, coach, olympiad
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
            out.append({**d, "p": r.p_known, "attempts": r.attempts, "skill_id": r.skill_id})
        if len(out) == limit:
            break
    return out


def week_summary(user_id: str) -> dict:
    since = datetime.now(timezone.utc) - timedelta(days=7)
    q = Attempt.query.filter(Attempt.user_id == user_id, Attempt.created_at >= since)
    mastered = Mastery.query.filter(Mastery.user_id == user_id,
                                    Mastery.p_known >= bkt.MASTERY_THRESHOLD).count()
    return {"answers": q.count(), "correct": q.filter(Attempt.correct.is_(True)).count(), "mastered": mastered}


def open_mistakes(user_id: str, limit: int = 40) -> list[dict]:
    """Questions the student got wrong and hasn't answered right since, newest first.

    A mistake clears when they answer that same question right later: retrying
    a missed question after a gap is one of the most reliable ways to make it stick.
    """
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.module.in_(("ap", "review")))
            .order_by(Attempt.created_at, Attempt.id).all())
    last = {}
    for a in rows:
        last[a.item_id] = a  # latest answer per question wins
    wrong = sorted((a for a in last.values() if not a.correct), key=lambda a: (a.created_at, a.id), reverse=True)
    out = []
    for a in wrong:
        q = ap.lookup(a.item_id)
        d = describe(a.skill_id)
        if q is None or d is None:
            continue
        out.append({**q, "item_id": a.item_id, "picked": a.choice, "when": a.created_at,
                    "module": a.module, "skill_id": a.skill_id, "topic": d["name"], "where": d["where"]})
        if len(out) == limit:
            break
    return out


def _today(dt):
    if dt is None:
        return False
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt > datetime.now(timezone.utc) - timedelta(hours=12)


@bp.route("/")
@login_required
def index():
    return render_template("review.html", spots=weak_spots(current_user.id, limit=12),
                           mistakes=len(open_mistakes(current_user.id)))


@bp.route("/mistakes")
@login_required
def mistakes():
    items = open_mistakes(current_user.id)
    for m in items:
        m["fresh"] = _today(m["when"])
    return render_template("mistakes.html", items=items)


@bp.route("/mistakes/<item_id>")
@login_required
def retry(item_id):
    m = next((m for m in open_mistakes(current_user.id, limit=200) if m["item_id"] == item_id), None)
    if m is None:
        return redirect(url_for("review.mistakes"))
    return render_template("mistake_retry.html", q=m)


@bp.route("/mistakes/answer", methods=["POST"])
@login_required
def retry_answer():
    from .mastery import record_attempt, seconds_since
    item_id = request.form.get("item_id", "")
    choice = request.form.get("choice", "").strip().upper()[:1]
    m = next((m for m in open_mistakes(current_user.id, limit=200) if m["item_id"] == item_id), None)
    if m is None or choice not in "ABCD":
        return redirect(url_for("review.mistakes"))
    correct = choice == m["correct_answer"]
    record_attempt(current_user.id, m["module"], m["skill_id"], item_id, correct, choice=choice,
                   seconds=seconds_since(request.form.get("shown_at")))
    return render_template("mistake_result.html", q={**m, "correct": correct}, choice=choice,
                           left=len(open_mistakes(current_user.id)))


@bp.route("/switch", methods=["POST"])
@login_required
def switch():
    """From the "isn't clicking yet" card: try a different approach, and count misses fresh."""
    skill_id = request.form.get("skill_id", "")
    action = request.form.get("action", "keep")
    nxt = request.form.get("next") or url_for("main.dashboard")
    if not nxt.startswith("/"):
        nxt = url_for("main.dashboard")
    coach.reset(current_user.id, skill_id)
    if action in ("move", "step"):
        coach.snooze(skill_id)
    parts = skill_id.split(".")
    if action in ("tutor", "explain") and parts[0] == "tutor" and len(parts) == 3 and parts[1].isdigit():
        s = db.session.get(TutorSession, int(parts[1]))
        if s is None or s.user_id != current_user.id:
            abort(404)
        if action == "tutor":
            return redirect(url_for("tutor.chat", session_id=s.id, stuck=parts[2]) + "#latest")
        return redirect(url_for("tutor.explain", session_id=s.id, key=parts[2]))
    return redirect(nxt)


@bp.route("/idea")
@login_required
def idea():
    """Why the app thinks what it does about one idea: every answer and how it moved the estimate."""
    from . import learner
    skill_id = request.args.get("skill", "")
    d = describe(skill_id)
    if d is None:
        abort(404)
    return render_template("idea.html", d=d, skill_id=skill_id, e=learner.evidence(current_user.id, skill_id),
                           threshold=bkt.MASTERY_THRESHOLD)


@bp.route("/me")
@login_required
def me():
    """How you learn, from your own answers."""
    from . import learner
    return render_template("me.html", p=learner.profile(current_user.id))
