"""Share a quiz.

A student turns any notes into a link. Anyone who opens it can try three
questions right away, with no account. Then one tap saves a copy of the notes
to their own AEE (after signing in), so their progress is theirs.

Nothing personal is shared: the link shows the notes' title, key ideas and
questions, never the sharer's chat, answers or mastery.
"""
import secrets

from flask import Blueprint, abort, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required

from . import practice
from .ai import AIUnavailable
from .models import GeneratedQuestion
from .models import TutorMessage, TutorSession, db

bp = Blueprint("share", __name__)
PREVIEW_QUESTIONS = 3


@bp.route("/tutor/<int:session_id>/share", methods=["POST"])
@login_required
def make_link(session_id):
    s = db.session.get(TutorSession, session_id)
    if s is None or s.user_id != current_user.id:
        abort(404)
    if not s.share_token:
        s.share_token = secrets.token_urlsafe(9)
        db.session.commit()
    return redirect(url_for("tutor.chat", session_id=s.id, shared=1) + "#share")


def by_token(token: str) -> TutorSession:
    s = TutorSession.query.filter_by(share_token=token).first()
    if s is None:
        abort(404)
    return s


@bp.route("/s/<token>")
def landing(token):
    s = by_token(token)
    state = session.get(f"share_{token}")
    return render_template("share/landing.html", s=s, token=token, state=state, n=PREVIEW_QUESTIONS)


@bp.route("/s/<token>/try")
def try_question(token):
    s = by_token(token)
    state = session.get(f"share_{token}") or {"i": 0, "right": 0, "item": None}
    if state["i"] >= min(PREVIEW_QUESTIONS, len(s.concepts)):
        return redirect(url_for("share.landing", token=token))
    key = s.concepts[state["i"]]["key"]
    used = set(state.get("used", []))
    try:
        q = practice.notes_question(s, key, avoid=used)
    except AIUnavailable:
        # Couldn't write a checked question on this idea right now: use any checked question
        # on these notes the classmate hasn't seen, rather than stopping them at the door.
        spare = [g for g in GeneratedQuestion.query.filter_by(subject=f"tutor:{s.id}", verified=True).all()
                 if f"gen{g.id}" not in used]
        if not spare:
            if state["i"] > 0:  # they've answered some: finish with their score instead of an error
                state["done_early"] = True
                session[f"share_{token}"] = state
                return redirect(url_for("share.landing", token=token))
            return render_template("message.html", title="Questions are loading slowly",
                                   text="Please try again in a minute."), 503
        q = spare[0]
    state["item"] = f"gen{q.id}"
    state["used"] = sorted(used | {state["item"]})
    session[f"share_{token}"] = state
    return render_template("share/question.html", s=s, token=token, q=q, state=state, n=PREVIEW_QUESTIONS)


@bp.route("/s/<token>/answer", methods=["POST"])
def answer(token):
    s = by_token(token)
    state = session.get(f"share_{token}")
    item_id = request.form.get("item_id", "")
    choice = request.form.get("choice", "").strip().upper()[:1]
    if not state or item_id != state.get("item"):
        return redirect(url_for("share.try_question", token=token))
    g = practice.grade(item_id, choice)
    if g is None:
        abort(400)
    state["i"] += 1
    state["right"] += int(g["correct"])
    state["item"] = None
    session[f"share_{token}"] = state
    last = state["i"] >= min(PREVIEW_QUESTIONS, len(s.concepts))
    return render_template("share/result.html", s=s, token=token, q=g, choice=choice, state=state, last=last,
                           n=PREVIEW_QUESTIONS)


@bp.route("/s/<token>/save")
@login_required
def save(token):
    """Copy the shared notes into the student's own account (once)."""
    s = by_token(token)
    if s.user_id == current_user.id:
        return redirect(url_for("tutor.chat", session_id=s.id))
    mine = TutorSession.query.filter_by(user_id=current_user.id, shared_from=s.id).first()
    if mine is None:
        mine = TutorSession(user_id=current_user.id, title=s.title, source_text=s.source_text,
                            concepts=s.concepts, shared_from=s.id)
        mine.messages.append(TutorMessage(
            role="assistant",
            content=f"These notes on **{s.title}** were shared with you. I'll ask questions instead of "
                    f"lecturing. To start: what do you already know about this topic?"))
        db.session.add(mine)
        db.session.commit()
    return redirect(url_for("tutor.chat", session_id=mine.id))
