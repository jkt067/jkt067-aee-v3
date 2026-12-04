"""Basic checks that the skeleton works. Run with: pytest"""
import pytest

from aee import create_app
from aee.auth import save_user
from aee.config import TestConfig
from aee.models import Feedback, User, db


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def sign_in(app, client):
    user = save_user({"sub": "123", "email": "student@example.com", "name": "Test Student"})
    with client.session_transaction() as sess:
        sess["_user_id"] = user.id
        sess["_fresh"] = True
    return user


def test_home_page_loads(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"Sign in with Google" in r.data


def test_health_checks_database(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["database"] == "ok"


def test_dashboard_requires_login(client):
    r = client.get("/dashboard")
    assert r.status_code == 302
    assert "/auth/login" in r.headers["Location"]


def test_signed_in_student_sees_dashboard(app, client):
    sign_in(app, client)
    r = client.get("/dashboard")
    assert r.status_code == 200
    assert b"Hi, Test" in r.data


def test_save_user_creates_then_updates(app):
    save_user({"sub": "abc", "email": "a@example.com", "name": "First Name"})
    save_user({"sub": "abc", "email": "a@example.com", "name": "New Name"})
    assert User.query.count() == 1
    assert db.session.get(User, "abc").name == "New Name"


def test_feedback_is_saved(app, client):
    sign_in(app, client)
    client.post("/feedback", data={"message": "The button is broken"})
    assert Feedback.query.one().message == "The button is broken"


def test_unknown_page_is_friendly_404(client):
    r = client.get("/wp-login.php")
    assert r.status_code == 404
    assert b"Page not found" in r.data


def test_old_google_callback_address_still_routes(client):
    # No ?code from Google, so sign-in can't finish, but the route must exist (not 404).
    assert client.get("/auth/google/callback").status_code == 400
