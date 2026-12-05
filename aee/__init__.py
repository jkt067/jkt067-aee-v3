"""Builds the Flask app. Everything starts here."""
from flask import Flask, render_template
from werkzeug.middleware.proxy_fix import ProxyFix

from .config import Config
from .models import db


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Railway sits in front of the app as a proxy; this makes Flask see the real
    # https:// address, which Google sign-in needs for its redirect URL.
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    db.init_app(app)

    from .auth import init_auth
    init_auth(app)

    from .routes import bp as main_bp
    app.register_blueprint(main_bp)

    from .ap import bp as ap_bp
    app.register_blueprint(ap_bp)

    from .tutor import bp as tutor_bp
    app.register_blueprint(tutor_bp)

    from .olympiad import bp as olympiad_bp
    app.register_blueprint(olympiad_bp)

    from .review import bp as review_bp
    app.register_blueprint(review_bp)

    from .study import bp as study_bp
    app.register_blueprint(study_bp)

    from .share import bp as share_bp
    app.register_blueprint(share_bp)

    from .account import bp as account_bp
    app.register_blueprint(account_bp)

    app.jinja_env.globals["now_ts"] = lambda: int(__import__("time").time())

    @app.template_filter("chat")
    def chat_format(text):
        """Escape the text, then allow **bold** and line breaks. Nothing else gets through."""
        import re
        from markupsafe import Markup, escape
        safe = str(escape(text))
        safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
        safe = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", safe)
        safe = re.sub(r"(?m)^#{1,6}\s+", "", safe)          # stray markdown headings
        safe = re.sub(r"(?m)^\s*[-*]\s+", "• ", safe)        # markdown bullets -> real bullets
        safe = re.sub(r"\n{3,}", "\n\n", safe)
        return Markup(safe.replace("\n", "<br>"))

    @app.after_request
    def security_headers(resp):
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("X-Frame-Options", "DENY")
        resp.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        return resp

    from .ai import DailyLimitReached

    @app.errorhandler(DailyLimitReached)
    def daily_limit(_):
        return render_template("message.html", title="That's a lot of studying for one day",
                               text="You've reached today's limit for AI help, which keeps AEE free for everyone. "
                                    "Everything you've done is saved. It resets tomorrow."), 429

    @app.errorhandler(413)
    def too_big(_):
        return render_template("message.html", title="That file is too big",
                               text="Files can be up to 10 MB. Try a smaller PDF, or paste the text instead."), 413

    @app.errorhandler(404)
    def not_found(_):
        return render_template("message.html", title="Page not found",
                               text="That page doesn't exist."), 404

    @app.errorhandler(500)
    def server_error(_):
        db.session.rollback()  # never leave a broken transaction behind
        return render_template("message.html", title="Something broke",
                               text="That's on us. Please try again in a minute."), 500

    with app.app_context():
        db.create_all()  # creates the v3_ tables if they don't exist yet
        from . import migrations
        migrations.run(db)  # adds columns that were introduced after a table existed

    return app
