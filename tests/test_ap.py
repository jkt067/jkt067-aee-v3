"""AP practice: question choice, grading, mastery updates and AI-question checks."""
import pytest

from aee import ap, bkt
from aee.ai import AIUnavailable
from aee.models import Attempt, GeneratedQuestion, Mastery, db
from tests.test_skeleton import app, client, sign_in  # noqa: F401  (pytest fixtures)


def test_catalog_has_38_subjects():
    assert len(ap.subjects()) == 38


def test_bank_questions_have_valid_answers():
    for problems in ap.bank().values():
        for p in problems:
            assert p["correct_answer"] in ap.LETTERS
            assert len(p["choices"]) >= 2


def test_practice_page_shows_a_question(app, client):
    sign_in(app, client)
    r = client.get("/ap/ap_calculus_ab")
    assert r.status_code == 200
    assert b"Check answer" in r.data


def test_correct_answer_raises_mastery(app, client):
    user = sign_in(app, client)
    p = ap.bank()["ap_calculus_ab"][0]
    r = client.post("/ap/ap_calculus_ab/answer", data={"item_id": p["id"], "choice": p["correct_answer"]})
    assert r.status_code == 200 and b"Correct" in r.data
    row = db.session.get(Mastery, (user.id, p["skill_id"]))
    assert row.p_known == pytest.approx(bkt.update(bkt.DEFAULT.init, True))
    assert Attempt.query.count() == 1


def test_wrong_answer_lowers_mastery(app, client):
    user = sign_in(app, client)
    p = ap.bank()["ap_calculus_ab"][0]
    wrong = next(L for L in ap.LETTERS if L != p["correct_answer"])
    client.post("/ap/ap_calculus_ab/answer", data={"item_id": p["id"], "choice": wrong})
    assert db.session.get(Mastery, (user.id, p["skill_id"])).p_known < bkt.DEFAULT.init


def test_weakest_skill_is_picked(app, client):
    user = sign_in(app, client)
    skills = [sid for sid, _ in ap.skills_for("ap_calculus_ab")]
    for sid in skills[1:]:
        db.session.add(Mastery(user_id=user.id, skill_id=sid, p_known=0.9, attempts=5))
    db.session.commit()
    assert ap.pick_skill(user.id, "ap_calculus_ab")[0] == skills[0]


def test_unknown_subject_is_404(app, client):
    sign_in(app, client)
    assert client.get("/ap/not_a_subject").status_code == 404


def test_ai_subject_uses_saved_question_without_calling_ai(app, client, monkeypatch):
    user = sign_in(app, client)
    monkeypatch.setattr(ap, "pick_skill", lambda u, s, p=None, a=frozenset(): ("ap_physics_2.feedback_loops", "Feedback loops"))
    db.session.add(GeneratedQuestion(subject="ap_physics_2", skill_id="ap_physics_2.feedback_loops",
                                     prompt="Which describes negative feedback in body temperature?",
                                     choices=["A) a", "B) b", "C) c", "D) d"], correct_answer="B",
                                     verified=True))
    db.session.commit()
    monkeypatch.setattr(ap, "generate_question", lambda *a: pytest.fail("should reuse saved question"))
    q = ap.next_question(user.id, "ap_physics_2")
    assert q["item_id"].startswith("gen")


def test_ai_failure_shows_friendly_page(app, client, monkeypatch):
    sign_in(app, client)
    def boom(*a): raise AIUnavailable("down")
    monkeypatch.setattr(ap, "generate_question", boom)
    r = client.get("/ap/ap_physics_2")
    assert r.status_code == 503 and b"Please try again" in r.data


@pytest.mark.parametrize("bad", [
    {"prompt": "too short", "choices": ["A) 1", "B) 2", "C) 3", "D) 4"], "correct_answer": "A"},
    {"prompt": "A long enough question prompt here?", "choices": ["A) 1", "B) 2", "C) 3"], "correct_answer": "A"},
    {"prompt": "A long enough question prompt here?", "choices": ["A) 1", "B) 2", "C) 3", "D) 4"], "correct_answer": "E"},
    {"prompt": "A long enough question prompt here?", "choices": ["1", "2", "3", "4"], "correct_answer": "A"},
])
def test_badly_shaped_ai_questions_are_rejected(bad):
    with pytest.raises(AIUnavailable):
        ap.validate_generated(bad)
