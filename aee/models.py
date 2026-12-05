"""Database tables.

Every table name starts with "v3_" so v3 can share the same Postgres database
as the old site without touching any of its tables.
"""
from datetime import datetime, timezone

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def _now():
    return datetime.now(timezone.utc)


class User(db.Model, UserMixin):
    """One row per student. The id is Google's permanent account id ("sub")."""
    __tablename__ = "v3_users"

    id = db.Column(db.String(64), primary_key=True)
    email = db.Column(db.String(255), unique=True, index=True)
    name = db.Column(db.String(255))
    picture = db.Column(db.String(1024))
    created_at = db.Column(db.DateTime(timezone=True), default=_now)
    last_login_at = db.Column(db.DateTime(timezone=True), default=_now)
    help_language = db.Column(db.String(32), default="English")  # language for hints and explanations


class Attempt(db.Model):
    """One answer a student gave. This is the raw evidence BKT learns from."""
    __tablename__ = "v3_attempts"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(64), db.ForeignKey("v3_users.id"), index=True, nullable=False)
    module = db.Column(db.String(32), nullable=False)    # "ap", "olympiad" or "tutor"
    skill_id = db.Column(db.String(128), nullable=False)  # e.g. "ap_bio.unit3.cell_respiration"
    item_id = db.Column(db.String(128))                   # which question
    correct = db.Column(db.Boolean, nullable=False)
    choice = db.Column(db.String(8))                      # letter picked, for multiple choice
    seconds = db.Column(db.Integer)                       # time from seeing the question to answering
    hints = db.Column(db.Integer)                         # hints used before answering (olympiad)
    predicted = db.Column(db.Float)                       # BKT's chance of a right answer, made before it
    p_before = db.Column(db.Float)                        # p_known before this answer
    created_at = db.Column(db.DateTime(timezone=True), default=_now)


class SkillParams(db.Model):
    """BKT numbers learned from AEE's own students for one skill or skill family (see fit.py)."""
    __tablename__ = "v3_skill_params"

    skill_id = db.Column(db.String(128), primary_key=True)
    init = db.Column(db.Float, nullable=False)
    learn = db.Column(db.Float, nullable=False)
    guess = db.Column(db.Float, nullable=False)
    slip = db.Column(db.Float, nullable=False)
    answers = db.Column(db.Integer)
    students = db.Column(db.Integer)
    log_loss_default = db.Column(db.Float)
    log_loss_fitted = db.Column(db.Float)
    fitted_at = db.Column(db.DateTime(timezone=True), default=_now, onupdate=_now)


class Mastery(db.Model):
    """BKT's current estimate: the probability this student knows this skill."""
    __tablename__ = "v3_mastery"

    user_id = db.Column(db.String(64), db.ForeignKey("v3_users.id"), primary_key=True)
    skill_id = db.Column(db.String(128), primary_key=True)
    p_known = db.Column(db.Float, nullable=False)
    attempts = db.Column(db.Integer, nullable=False, default=0)
    stuck_reset_at = db.Column(db.DateTime(timezone=True))  # last time they switched approach (coach.py)
    updated_at = db.Column(db.DateTime(timezone=True), default=_now, onupdate=_now)


class GeneratedQuestion(db.Model):
    """A multiple-choice question the AI wrote, saved so it can be reused and reviewed.

    Used for AP subjects that don't have hand-written questions yet.
    """
    __tablename__ = "v3_generated_questions"

    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(64), index=True, nullable=False)
    skill_id = db.Column(db.String(128), index=True, nullable=False)
    prompt = db.Column(db.Text, nullable=False)
    choices = db.Column(db.JSON, nullable=False)        # ["A) ...", "B) ...", "C) ...", "D) ..."]
    correct_answer = db.Column(db.String(1), nullable=False)
    explanation = db.Column(db.Text)
    why_wrong = db.Column(db.JSON)                      # {"B": "the mistake that leads to B", ...}
    verified = db.Column(db.Boolean, default=False)     # an independent solver agreed with the key
    created_at = db.Column(db.DateTime(timezone=True), default=_now)


class TutorSession(db.Model):
    """One document a student uploaded, plus the key concepts pulled from it."""
    __tablename__ = "v3_tutor_sessions"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(64), db.ForeignKey("v3_users.id"), index=True, nullable=False)
    title = db.Column(db.String(255), nullable=False)
    source_text = db.Column(db.Text, nullable=False)
    concepts = db.Column(db.JSON, nullable=False, default=list)  # [{"key": "...", "name": "..."}]
    share_token = db.Column(db.String(32), unique=True, index=True)  # set when the student shares it
    shared_from = db.Column(db.Integer)  # the session this was copied from, if any
    created_at = db.Column(db.DateTime(timezone=True), default=_now)
    messages = db.relationship("TutorMessage", backref="session", order_by="TutorMessage.id",
                               cascade="all, delete-orphan")


class TutorMessage(db.Model):
    __tablename__ = "v3_tutor_messages"

    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey("v3_tutor_sessions.id"), index=True, nullable=False)
    role = db.Column(db.String(16), nullable=False)  # "user" or "assistant"
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=_now)


class OlympiadHints(db.Model):
    """The three hints for one olympiad problem, written once by the AI and reused."""
    __tablename__ = "v3_olympiad_hints"

    problem_id = db.Column(db.String(128), primary_key=True)
    hints = db.Column(db.JSON, nullable=False)  # [hint1, hint2, hint3]
    created_at = db.Column(db.DateTime(timezone=True), default=_now)


class GovernanceLog(db.Model):
    """A record of every AI reply the governance check changed or flagged."""
    __tablename__ = "v3_governance_log"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(64))
    where = db.Column(db.String(64))
    original = db.Column(db.Text)
    shown = db.Column(db.Text)
    rewrites = db.Column(db.JSON)
    flags = db.Column(db.JSON)
    created_at = db.Column(db.DateTime(timezone=True), default=_now)


class Test(db.Model):
    """An upcoming test the student is preparing for, and what it covers."""
    __tablename__ = "v3_tests"
    __test__ = False  # tells pytest this isn't a test class

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(64), db.ForeignKey("v3_users.id"), index=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    date = db.Column(db.Date, nullable=False)
    tutor_session_ids = db.Column(db.JSON, nullable=False, default=list)
    ap_subjects = db.Column(db.JSON, nullable=False, default=list)
    created_at = db.Column(db.DateTime(timezone=True), default=_now)


class AICost(db.Model):
    """Tokens used per day and model, to see what the app actually costs."""
    __tablename__ = "v3_ai_cost"

    day = db.Column(db.Date, primary_key=True)
    model = db.Column(db.String(64), primary_key=True)
    calls = db.Column(db.Integer, nullable=False, default=0)
    input_tokens = db.Column(db.BigInteger, nullable=False, default=0)
    output_tokens = db.Column(db.BigInteger, nullable=False, default=0)
    cache_write_tokens = db.Column(db.BigInteger, nullable=False, default=0)
    cache_read_tokens = db.Column(db.BigInteger, nullable=False, default=0)


class AIUsage(db.Model):
    """How many AI calls each student made each day (for the daily limit)."""
    __tablename__ = "v3_ai_usage"

    user_id = db.Column(db.String(64), primary_key=True)
    day = db.Column(db.Date, primary_key=True)
    calls = db.Column(db.Integer, nullable=False, default=0)


class Feedback(db.Model):
    """Anything a student tells us through the feedback button."""
    __tablename__ = "v3_feedback"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(64), db.ForeignKey("v3_users.id"))
    page = db.Column(db.String(255))
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=_now)
