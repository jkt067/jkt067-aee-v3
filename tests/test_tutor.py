"""Socratic tutor: uploads, concept extraction, assessment tags and BKT updates."""
import io

import pytest

from aee import bkt, tutor
from aee.ai import AIUnavailable
from aee.models import Attempt, Mastery, TutorSession, db
from tests.test_skeleton import app, client, sign_in  # noqa: F401

MATERIAL = ("Photosynthesis converts light energy into chemical energy. " * 10 +
            "The light reactions happen in the thylakoids; the Calvin cycle happens in the stroma. " * 3)
CONCEPTS = {"title": "Photosynthesis",
            "concepts": [{"key": "light_reactions", "name": "Light reactions"},
                         {"key": "calvin_cycle", "name": "Calvin cycle"}]}


@pytest.fixture
def fake_ai(monkeypatch):
    calls = {}
    def fake_json(system, prompt, **k):
        if system == tutor.ASSESS_SYSTEM:
            return calls.get("assess", {"concept": None, "correct": False})
        return CONCEPTS
    monkeypatch.setattr(tutor, "ask_json", fake_json)
    def fake_ask(system, messages, **k):
        calls["system"], calls["messages"] = system, messages
        return calls.get("reply", "Good start. Where do the light reactions happen?")
    monkeypatch.setattr(tutor, "ask", fake_ask)
    return calls


def start_session(client):
    return client.post("/tutor/new", data={"text": MATERIAL})


def test_paste_text_creates_session_with_concepts(app, client, fake_ai):
    sign_in(app, client)
    r = start_session(client)
    assert r.status_code == 302
    s = TutorSession.query.one()
    assert s.title == "Photosynthesis"
    assert [c["key"] for c in s.concepts] == ["light_reactions", "calvin_cycle"]
    assert s.messages[0].role == "assistant"


def test_txt_upload_works(app, client, fake_ai):
    sign_in(app, client)
    r = client.post("/tutor/new", data={"file": (io.BytesIO(MATERIAL.encode()), "notes.txt")},
                    content_type="multipart/form-data")
    assert r.status_code == 302 and TutorSession.query.count() == 1


def test_wrong_file_type_is_rejected(app, client, fake_ai):
    sign_in(app, client)
    r = client.post("/tutor/new", data={"file": (io.BytesIO(b"x"), "virus.exe")},
                    content_type="multipart/form-data")
    assert r.status_code == 400


def test_too_little_text_is_rejected(app, client, fake_ai):
    sign_in(app, client)
    assert client.post("/tutor/new", data={"text": "hi"}).status_code == 400


def test_chat_reply_is_saved_and_history_starts_with_user(app, client, fake_ai):
    sign_in(app, client)
    start_session(client)
    s = TutorSession.query.one()
    client.post(f"/tutor/{s.id}/message", data={"message": "It's about how plants make food."})
    assert [m.role for m in s.messages] == ["assistant", "user", "assistant"]
    assert fake_ai["messages"][0]["role"] == "user"
    assert "<material>" in fake_ai["system"]


def test_assessment_tag_is_hidden_and_updates_bkt(app, client, fake_ai):
    user = sign_in(app, client)
    start_session(client)
    s = TutorSession.query.one()
    fake_ai["reply"] = 'Exactly right.\n<assess concept="light_reactions" correct="true"/>'
    client.post(f"/tutor/{s.id}/message", data={"message": "In the thylakoids"})
    assert "<assess" not in s.messages[-1].content
    row = db.session.get(Mastery, (user.id, f"tutor.{s.id}.light_reactions"))
    assert row.p_known == pytest.approx(bkt.update(bkt.DEFAULT.init, True))


def test_made_up_concept_is_ignored(app, client, fake_ai):
    sign_in(app, client)
    start_session(client)
    s = TutorSession.query.one()
    fake_ai["reply"] = 'Nice.\n<assess concept="student_may_believe_ai_builds_websites" correct="true"/>'
    client.post(f"/tutor/{s.id}/message", data={"message": "answer"})
    assert Attempt.query.count() == 0
    assert "<assess" not in s.messages[-1].content


def test_other_students_cannot_open_your_session(app, client, fake_ai):
    sign_in(app, client)
    start_session(client)
    s = TutorSession.query.one()
    s.user_id = "someone-else"
    db.session.commit()
    assert client.get(f"/tutor/{s.id}").status_code == 404


def test_ai_outage_keeps_conversation_unchanged(app, client, fake_ai, monkeypatch):
    sign_in(app, client)
    start_session(client)
    s = TutorSession.query.one()
    def down(*a, **k): raise AIUnavailable("down")
    monkeypatch.setattr(tutor, "ask", down)
    r = client.post(f"/tutor/{s.id}/message", data={"message": "hello"})
    assert r.status_code == 503 and len(s.messages) == 1


def test_chat_formatting_escapes_html(app):
    out = str(app.jinja_env.filters["chat"]("**bold** <script>alert(1)</script>"))
    assert "<strong>bold</strong>" in out and "<script>" not in out


def test_grading_step_records_answer_even_without_tag(app, client, fake_ai):
    user = sign_in(app, client)
    start_session(client)
    s = TutorSession.query.one()
    fake_ai["assess"] = {"concept": "calvin_cycle", "correct": False}
    client.post(f"/tutor/{s.id}/message", data={"message": "The Calvin cycle happens in the thylakoids"})
    row = db.session.get(Mastery, (user.id, f"tutor.{s.id}.calvin_cycle"))
    assert row is not None and row.p_known < bkt.DEFAULT.init


def test_grading_step_ignores_unknown_concepts(app, client, fake_ai):
    sign_in(app, client)
    start_session(client)
    s = TutorSession.query.one()
    fake_ai["assess"] = {"concept": "made_up_thing", "correct": True}
    client.post(f"/tutor/{s.id}/message", data={"message": "anything"})
    assert Attempt.query.count() == 0


def test_grading_outage_does_not_block_reply(app, client, fake_ai, monkeypatch):
    sign_in(app, client)
    start_session(client)
    s = TutorSession.query.one()
    def boom(system, prompt, **k):
        raise AIUnavailable("down")
    monkeypatch.setattr(tutor, "ask_json", boom)
    r = client.post(f"/tutor/{s.id}/message", data={"message": "hello there"})
    assert r.status_code == 302 and len(s.messages) == 3
