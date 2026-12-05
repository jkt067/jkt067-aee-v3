"""Pages and small endpoints that aren't part of a learning module."""
from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import text

from .models import Feedback, db

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return render_template("index.html")


@bp.route("/dashboard")
@login_required
def dashboard():
    from .models import TutorSession
    from .practice import plan
    from .review import open_mistakes, week_summary, weak_spots
    from .study import upcoming_tests
    return render_template("dashboard.html", spots=weak_spots(current_user.id, limit=3),
                           week=week_summary(current_user.id), tests=upcoming_tests(current_user.id),
                           daily=len(plan(current_user.id)), mistakes=len(open_mistakes(current_user.id)),
                           has_notes=TutorSession.query.filter_by(user_id=current_user.id).count() > 0)


@bp.route("/feedback", methods=["POST"])
@login_required
def feedback():
    message = (request.form.get("message") or "").strip()
    if message:
        db.session.add(Feedback(user_id=current_user.id, page=request.referrer, message=message[:5000]))
        db.session.commit()
    return redirect(request.referrer or url_for("main.dashboard"))


@bp.route("/health")
def health():
    """Railway (and we) can hit this to check the app and database are alive."""
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify(status="ok", database="ok")
    except Exception:
        db.session.rollback()
        return jsonify(status="degraded", database="unreachable"), 503
