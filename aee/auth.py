"""Sign in with Google.

The flow:
1. /auth/login sends the student to Google.
2. Google sends them back to /auth/callback with a one-time code.
3. We trade that code for their profile (id, email, name), save or update the
   user, and log them in with a session cookie.
"""
from datetime import datetime, timezone

from authlib.integrations.flask_client import OAuth
from flask import Blueprint, current_app, redirect, render_template, request, session, url_for
from flask_login import LoginManager, login_user, logout_user

from .models import User, db

bp = Blueprint("auth", __name__, url_prefix="/auth")
login_manager = LoginManager()
oauth = OAuth()


def init_auth(app):
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    oauth.init_app(app)
    oauth.register(
        name="google",
        client_id=app.config["GOOGLE_CLIENT_ID"],
        client_secret=app.config["GOOGLE_CLIENT_SECRET"],
        server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
        client_kwargs={"scope": "openid email profile"},
    )
    app.register_blueprint(bp)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, user_id)


@bp.route("/login")
def login():
    nxt = request.args.get("next", "")
    if nxt.startswith("/") and not nxt.startswith("//"):  # only same-site paths, never another website
        session["next_url"] = nxt
    if not current_app.config["GOOGLE_CLIENT_ID"]:
        return render_template("message.html", title="Sign-in isn't set up",
                               text="GOOGLE_CLIENT_ID is missing on the server."), 503
    redirect_uri = current_app.config["GOOGLE_REDIRECT_URI"] or url_for("auth.callback", _external=True)
    return oauth.google.authorize_redirect(redirect_uri)


@bp.route("/callback")
@bp.route("/google/callback")  # same address the old site registered with Google
def callback():
    try:
        token = oauth.google.authorize_access_token()
    except Exception as exc:  # cancelled, expired code, or a mismatched redirect
        current_app.logger.warning("Google callback failed: %s", exc)
        return render_template("message.html", title="Sign-in didn't finish",
                               text="Something went wrong with Google sign-in. Please try again."), 400

    info = token.get("userinfo") or {}
    if not info.get("sub"):
        return render_template("message.html", title="Sign-in didn't finish",
                               text="Google didn't send an account id. Please try again."), 400

    user = save_user(info)
    login_user(user, remember=True)
    return redirect(session.pop("next_url", None) or url_for("main.dashboard"))


@bp.route("/logout")
def logout():
    logout_user()
    session.clear()
    return redirect(url_for("main.index"))


def save_user(info: dict) -> User:
    """Create the user the first time they sign in; update their profile after that."""
    user = db.session.get(User, info["sub"])
    if user is None:
        user = User(id=info["sub"])
        db.session.add(user)
    user.email = info.get("email")
    user.name = info.get("name")
    user.picture = info.get("picture")
    user.last_login_at = datetime.now(timezone.utc)
    db.session.commit()
    return user
