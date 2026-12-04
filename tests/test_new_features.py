"""Test countdown, daily review, sharing, explain-it-back, settings, stats, sign-in return, migrations."""
from datetime import date, timedelta

import pytest
from sqlalchemy import create_engine, text

from aee import ap, bkt, practice, questions, tutor
from aee.mastery import record_attempt
from aee.models import (Attempt, GeneratedQuestion, Mastery, Test, TutorMessage, TutorSession, User, db)
from tests.test_skeleton import app, client, sign_in  # noqa: F401

MATERIAL = "Mitochondria make ATP through cellular respiration. " * 20
CONCEPTS = [{"key": "atp", "name": "ATP production"}, {"key": "resp", "name": "Cellular respiration"},
            {"key": "krebs", "name": "Krebs cycle"}]
QUESTION = {"prompt": "Where is most ATP made during cellular respiration?",
            "choices": ["A) Nucleus", "B) Mitochondria", "C) Ribosome", "D) Golgi"],
            "correct_answer": "B", "explanation": "Most ATP comes from the mitochondria."}


@pytest.fixture
def notes(app):
    def make(user_id):
        s = TutorSession(user_id=user_id, title="Cell energy", source_text=MATERIAL, concepts=CONCEPTS)
        s.messages.append(TutorMessage(role="assistant", content="hi"))
        db.session.add(s)
        db.session.commit()
        return s
    return make


@pytest.fixture
def fake_quiz(monkeypatch):
    calls = {"n": 0}
    def fake(system, prompt, **k):
        if system == questions.SOLVER_SYSTEM:
            return {"answer": QUESTION["correct_answer"], "only_one_correct": True, "clear": True}
        if system == questions.FEEDBACK_CHECK_SYSTEM:
            return {"accurate": True}
        calls["n"] += 1
        return dict(QUESTION)
    monkeypatch.setattr(questions, "ask_json", fake)
    return calls


# ----- scheduler -----

def test_priority_prefers_weak_and_stale():
    from datetime import datetime, timezone
    now = datetime.now(timezone.utc)
    weak_recent = practice.priority(0.2, now)
    strong_recent = practice.priority(0.97, now)
    strong_stale = practice.priority(0.97, now - timedelta(days=10))
    assert weak_recent > strong_stale > strong_recent


def test_daily_plan_only_uses_practiced_skills(app, client, notes):
    user = sign_in(app, client)
    s = notes(user.id)
    assert practice.plan(user.id) == []
    record_attempt(user.id, "tutor", f"tutor.{s.id}.atp", "x", False)
    assert practice.plan(user.id) == [f"tutor.{s.id}.atp"]


# ----- daily review -----

def test_daily_review_full_session(app, client, notes, fake_quiz):
    user = sign_in(app, client)
    s = notes(user.id)
    record_attempt(user.id, "tutor", f"tutor.{s.id}.atp", "x", False)
    assert client.get("/review/daily").status_code == 302
    r = client.get("/review/question")
    assert b"Question 1 of 1" in r.data
    item = GeneratedQuestion.query.one()
    r = client.post("/review/answer", data={"item_id": f"gen{item.id}", "choice": "B"})
    assert b"Correct" in r.data
    assert b"Done for today" in client.get("/review/question").data
    # double-submitting the same answer doesn't count twice
    client.post("/review/answer", data={"item_id": f"gen{item.id}", "choice": "B"})
    assert Attempt.query.filter_by(module="review").count() == 1


def test_notes_questions_are_saved_and_reused(app, client, notes, fake_quiz):
    user = sign_in(app, client)
    s = notes(user.id)
    practice.notes_question(s, "atp", avoid=set())
    practice.notes_question(s, "atp", avoid=set())
    assert fake_quiz["n"] == 1


def test_daily_review_empty_state(app, client):
    sign_in(app, client)
    assert b"Nothing to review yet" in client.get("/review/daily").data


# ----- test countdown -----

def test_create_test_and_see_countdown(app, client, notes):
    user = sign_in(app, client)
    s = notes(user.id)
    when = date.today() + timedelta(days=5)
    r = client.post("/tests/new", data={"name": "Bio unit 3", "date": when.isoformat(),
                                        "notes": str(s.id), "ap": "ap_biology"})
    assert r.status_code == 302
    page = client.get(r.headers["Location"])
    assert b"Bio unit 3" in page.data and b"days left" in page.data and b"Krebs cycle" in page.data
    assert b"Bio unit 3" in client.get("/dashboard").data


def test_test_session_includes_untouched_ideas(app, client, notes, fake_quiz):
    user = sign_in(app, client)
    s = notes(user.id)
    t = Test(user_id=user.id, name="Quiz", date=date.today() + timedelta(days=2), tutor_session_ids=[s.id], ap_subjects=[])
    db.session.add(t)
    db.session.commit()
    assert client.get(f"/tests/{t.id}/session").status_code == 302
    assert b"Question 1 of 3" in client.get("/review/question").data


@pytest.mark.parametrize("form,msg", [
    ({"name": "", "date": "2099-01-01", "ap": "ap_biology"}, b"Give the test a name"),
    ({"name": "X", "date": "2000-01-01", "ap": "ap_biology"}, b"Pick a date"),
    ({"name": "X", "date": "2099-01-01"}, b"Choose at least one"),
])
def test_bad_test_forms_explain_the_problem(app, client, form, msg):
    sign_in(app, client)
    r = client.post("/tests/new", data=form)
    assert r.status_code == 400 and msg in r.data


def test_cannot_use_someone_elses_notes_in_a_test(app, client, notes):
    sign_in(app, client)
    theirs = notes("someone-else")
    r = client.post("/tests/new", data={"name": "X", "date": "2099-01-01", "notes": str(theirs.id)})
    assert r.status_code == 400


# ----- sharing -----

def test_share_flow_anonymous_then_save(app, client, notes, fake_quiz):
    owner = sign_in(app, client)
    s = notes(owner.id)
    client.post(f"/tutor/{s.id}/share")
    token = db.session.get(TutorSession, s.id).share_token
    assert token

    friend = app.test_client()  # not signed in
    assert b"Try 3 quick questions" in friend.get(f"/s/{token}").data
    for _ in range(3):
        friend.get(f"/s/{token}/try")
        item = GeneratedQuestion.query.order_by(GeneratedQuestion.id.desc()).first()
        friend.post(f"/s/{token}/answer", data={"item_id": f"gen{item.id}", "choice": "B"})
    assert b"You got 3 of 3" in friend.get(f"/s/{token}").data

    # saving requires sign-in and comes back to the share page afterwards
    r = friend.get(f"/s/{token}/save")
    assert r.status_code == 302 and "/auth/login" in r.headers["Location"]

    db.session.add(User(id="friend", email="f@x.y", name="Friend"))
    db.session.commit()
    with friend.session_transaction() as sess:
        sess["_user_id"] = "friend"
    friend.get(f"/s/{token}/save")
    friend.get(f"/s/{token}/save")  # saving twice makes one copy
    copies = TutorSession.query.filter_by(user_id="friend").all()
    assert len(copies) == 1 and copies[0].shared_from == s.id
    assert Attempt.query.filter_by(user_id="friend").count() == 0  # anonymous tries aren't recorded as theirs


def test_share_page_hides_private_chat(app, client, notes):
    owner = sign_in(app, client)
    s = notes(owner.id)
    s.messages.append(TutorMessage(role="user", content="my secret answer"))
    s.share_token = "tok123"
    db.session.commit()
    assert b"my secret answer" not in app.test_client().get("/s/tok123").data


def test_unknown_share_link_is_404(app):
    assert app.test_client().get("/s/nope").status_code == 404


def test_only_owner_can_create_share_link(app, client, notes):
    sign_in(app, client)
    theirs = notes("someone-else")
    assert client.post(f"/tutor/{theirs.id}/share").status_code == 404


# ----- explain it back -----

def test_explain_solid_raises_mastery(app, client, notes, monkeypatch):
    user = sign_in(app, client)
    s = notes(user.id)
    monkeypatch.setattr(tutor, "ask_json", lambda *a, **k: {
        "verdict": "solid", "got_right": "You explained it well.", "gaps": "", "follow_up": "Why oxygen?"})
    r = client.post(f"/tutor/{s.id}/explain/atp", data={"explanation": "ATP is made in the mitochondria by respiration."})
    assert b"got it" in r.data
    assert db.session.get(Mastery, (user.id, f"tutor.{s.id}.atp")).p_known > bkt.DEFAULT.init


def test_explain_partial_leaves_mastery_alone(app, client, notes, monkeypatch):
    user = sign_in(app, client)
    s = notes(user.id)
    monkeypatch.setattr(tutor, "ask_json", lambda *a, **k: {"verdict": "partial", "got_right": "x", "gaps": "y", "follow_up": "z"})
    client.post(f"/tutor/{s.id}/explain/atp", data={"explanation": "Something about energy in cells, roughly."})
    assert Mastery.query.count() == 0


def test_explain_too_short(app, client, notes):
    user = sign_in(app, client)
    s = notes(user.id)
    assert client.post(f"/tutor/{s.id}/explain/atp", data={"explanation": "idk"}).status_code == 400


# ----- settings, language, delete -----

def test_language_setting_reaches_the_tutor_prompt(app, client, notes):
    user = sign_in(app, client)
    client.post("/settings", data={"help_language": "Spanish"})
    s = notes(user.id)
    assert "in Spanish" in tutor.tutor_system_prompt(s, db.session.get(User, user.id))


def test_unknown_language_is_ignored(app, client):
    user = sign_in(app, client)
    client.post("/settings", data={"help_language": "Klingon"})
    assert db.session.get(User, user.id).help_language in (None, "English")


def test_delete_my_data(app, client, notes):
    user = sign_in(app, client)
    notes(user.id)
    record_attempt(user.id, "ap", "ap_chemistry.unit1", "x", True)
    assert client.post("/settings/delete", data={"confirm": "nope"}).status_code == 400
    client.post("/settings/delete", data={"confirm": "DELETE"})
    assert User.query.count() == 0 and TutorSession.query.count() == 0 and Attempt.query.count() == 0


def test_stats_page_is_hidden_from_students(app, client, monkeypatch):
    sign_in(app, client)
    monkeypatch.setenv("ADMIN_EMAILS", "founder@example.com")
    assert client.get("/admin").status_code == 404
    monkeypatch.setenv("ADMIN_EMAILS", "student@example.com")
    assert client.get("/admin").status_code == 200


# ----- sign-in return and safety -----

def test_login_remembers_where_you_were(app, client):
    app.config["GOOGLE_CLIENT_ID"] = None  # stop before Google; we only check what's remembered
    client.get("/auth/login?next=/s/abc")
    with client.session_transaction() as sess:
        assert sess.get("next_url") == "/s/abc"


def test_login_refuses_offsite_next(app, client):
    app.config["GOOGLE_CLIENT_ID"] = None
    client.get("/auth/login?next=//evil.example.com")
    with client.session_transaction() as sess:
        assert "next_url" not in sess


# ----- migrations -----

def test_migration_adds_new_columns_to_old_tables(tmp_path):
    from flask import Flask
    from aee import migrations
    from aee.models import db as _db
    path = tmp_path / "old.db"
    eng = create_engine(f"sqlite:///{path}")
    with eng.begin() as c:
        c.execute(text("CREATE TABLE v3_users (id VARCHAR(64) PRIMARY KEY, email VARCHAR(255))"))
        c.execute(text("CREATE TABLE v3_tutor_sessions (id INTEGER PRIMARY KEY, user_id VARCHAR(64))"))
    app = Flask("m")
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{path}"
    _db.init_app(app)
    with app.app_context():
        migrations.run(_db)
        migrations.run(_db)  # running twice is safe
        from sqlalchemy import inspect
        cols = {c["name"] for c in inspect(_db.engine).get_columns("v3_tutor_sessions")}
        assert {"share_token", "shared_from"} <= cols


# ----- safety and cost -----

def test_daily_ai_limit_shows_friendly_page(app, client, notes, monkeypatch):
    from aee import ai
    user = sign_in(app, client)
    s = notes(user.id)
    app.config["AI_DAILY_LIMIT"] = 2
    app.config["ANTHROPIC_API_KEY"] = "test-key"

    class FakeClient:
        class messages:
            @staticmethod
            def create(**k):
                class R: content = [type("B", (), {"type": "text", "text": "Good. What's next?"})()]
                return R()
    import anthropic
    monkeypatch.setattr(anthropic, "Anthropic", lambda **k: FakeClient())
    monkeypatch.setattr(tutor, "assess", lambda *a: None)
    for _ in range(2):
        assert client.post(f"/tutor/{s.id}/message", data={"message": "hi"}).status_code == 302
    r = client.post(f"/tutor/{s.id}/message", data={"message": "hi"})
    assert r.status_code == 429 and b"resets tomorrow" in r.data


def test_security_headers_present(client):
    r = client.get("/")
    assert r.headers["X-Frame-Options"] == "DENY"
    assert r.headers["X-Content-Type-Options"] == "nosniff"


def test_remember_cookie_is_same_site(app):
    assert app.config["REMEMBER_COOKIE_SAMESITE"] == "Lax"
    assert app.config["SESSION_COOKIE_SAMESITE"] == "Lax"


def test_huge_upload_is_refused_nicely(app, client):
    import io
    sign_in(app, client)
    big = io.BytesIO(b"x" * (11 * 1024 * 1024))
    r = client.post("/tutor/new", data={"file": (big, "big.txt")}, content_type="multipart/form-data")
    assert r.status_code == 413 and b"too big" in r.data
