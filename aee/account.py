"""Settings (help language, delete my data) and a private stats page for the founder."""
import os
from datetime import date, datetime, timedelta, timezone

from flask import Blueprint, abort, redirect, render_template, request, url_for
from flask_login import current_user, login_required, logout_user
from sqlalchemy import func

from .ai import dollars
from .models import (AICost, Attempt, Feedback, GovernanceLog, Mastery, Test, TutorSession, User, db)

bp = Blueprint("account", __name__)

LANGUAGES = ["English", "Spanish", "Punjabi", "Hindi", "Urdu", "Vietnamese", "Chinese (Simplified)",
             "Korean", "Arabic", "Tagalog", "Portuguese", "French", "Amharic", "Bengali"]


def language_instruction(user) -> str:
    """Extra prompt text so hints and explanations come in the student's chosen language."""
    lang = getattr(user, "help_language", None) or "English"
    if lang == "English" or lang not in LANGUAGES:
        return ""
    return (f"\n\nLanguage: write ALL of your reply in {lang}, even though the material and the student's "
            f"messages may be in English. The student's class is taught in English, so after each important "
            f"technical term, add the English term in parentheses.")


@bp.route("/settings", methods=["GET", "POST"])
@login_required
def settings():
    saved = False
    if request.method == "POST":
        lang = request.form.get("help_language")
        if lang in LANGUAGES:
            current_user.help_language = lang
            db.session.commit()
            saved = True
    return render_template("account/settings.html", languages=LANGUAGES, saved=saved)


@bp.route("/settings/delete", methods=["POST"])
@login_required
def delete_data():
    if request.form.get("confirm") != "DELETE":
        return render_template("account/settings.html", languages=LANGUAGES,
                               error="Type DELETE to confirm."), 400
    uid = current_user.id
    for s in TutorSession.query.filter_by(user_id=uid).all():
        db.session.delete(s)
    for model in (Attempt, Mastery, Feedback, Test, GovernanceLog):
        model.query.filter_by(user_id=uid).delete()
    User.query.filter_by(id=uid).delete()
    db.session.commit()
    logout_user()
    return render_template("message.html", title="Your data is deleted",
                           text="Your account, notes, answers and progress are gone. You can sign in again any time to start fresh.")


def is_admin() -> bool:
    admins = {e.strip().lower() for e in os.environ.get("ADMIN_EMAILS", "").split(",") if e.strip()}
    return current_user.is_authenticated and (current_user.email or "").lower() in admins


@bp.route("/admin")
@login_required
def stats():
    if not is_admin():
        abort(404)
    now = datetime.now(timezone.utc)
    week, two_weeks = now - timedelta(days=7), now - timedelta(days=14)
    active = {u for (u,) in db.session.query(Attempt.user_id).filter(Attempt.created_at >= week).distinct()}
    last_week = {u for (u,) in db.session.query(Attempt.user_id)
                 .filter(Attempt.created_at >= two_weeks, Attempt.created_at < week).distinct()}
    by_day = (db.session.query(func.date(Attempt.created_at), func.count(Attempt.id))
              .filter(Attempt.created_at >= now - timedelta(days=14))
              .group_by(func.date(Attempt.created_at)).order_by(func.date(Attempt.created_at)).all())
    data = {
        "users": User.query.filter(~User.id.like("smoke-%")).count(),
        "new_week": User.query.filter(User.created_at >= week, ~User.id.like("smoke-%")).count(),
        "active_week": len({u for u in active if not u.startswith("smoke-")}),
        "returned": len({u for u in active & last_week if not u.startswith("smoke-")}),
        "answers_week": Attempt.query.filter(Attempt.created_at >= week, ~Attempt.user_id.like("smoke-%")).count(),
        "notes": TutorSession.query.filter(~TutorSession.user_id.like("smoke-%")).count(),
        "shared": TutorSession.query.filter(TutorSession.share_token.isnot(None),
                                            ~TutorSession.user_id.like("smoke-%")).count(),
        "share_saves": TutorSession.query.filter(TutorSession.shared_from.isnot(None),
                                                 ~TutorSession.user_id.like("smoke-%")).count(),
        "tests": Test.query.filter(~Test.user_id.like("smoke-%")).count(),
        "by_day": [(str(d), n) for d, n in by_day],
        "feedback": Feedback.query.filter(~Feedback.user_id.like("smoke-%"))
                    .order_by(Feedback.created_at.desc()).limit(30).all(),
        "flags": GovernanceLog.query.order_by(GovernanceLog.created_at.desc()).limit(20).all(),
    }
    today = date.today()
    rows = AICost.query.filter(AICost.day >= today.replace(day=1)).all()

    def cost(rs):
        return sum(dollars(r.model, r.input_tokens, r.output_tokens, r.cache_write_tokens, r.cache_read_tokens)
                   for r in rs)
    data["cost_today"] = cost([r for r in rows if r.day == today])
    data["cost_month"] = cost(rows)
    data["calls_month"] = sum(r.calls for r in rows)
    days_so_far = today.day
    data["cost_projected"] = data["cost_month"] / days_so_far * 30 if days_so_far else 0
    from . import insights
    data["model"] = insights.model_accuracy()
    data["problems"] = insights.question_problems()
    data["dropoff"] = insights.tutor_dropoff()
    data["timing"] = insights.answer_timing()
    return render_template("account/admin.html", d=data)
