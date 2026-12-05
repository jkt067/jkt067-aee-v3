"""Olympiad prep: problem choice, hints, grading and the hinted-solve rule."""
import pytest

from aee import bkt, olympiad
from aee.ai import AIUnavailable
from aee.models import Attempt, Mastery, OlympiadHints, db
from tests.test_skeleton import app, client, sign_in  # noqa: F401


@pytest.fixture
def fake_ai(monkeypatch):
    state = {"verdict": "correct", "calls": 0}
    def fake(system, prompt, **k):
        state["calls"] += 1
        if "three escalating hints" in system:
            return {"hints": ["Think about parity.", "Use modular arithmetic.", "Consider n mod 4."]}
        return {"verdict": state["verdict"], "feedback": "Nice work.", "first_gap": ""}
    monkeypatch.setattr(olympiad, "ask_json", fake)
    return state


def a_problem(comp="IMO"):
    return olympiad.bank()[comp][0]


def test_bank_loaded_for_all_competitions():
    for comp in olympiad.COMPETITIONS:
        assert len(olympiad.bank()[comp]) >= 40
        assert olympiad.topics(comp)


def test_difficulty_follows_mastery():
    assert olympiad.target_difficulty(0.0, 4, 8) == 4
    assert olympiad.target_difficulty(1.0, 4, 8) == 8
    assert olympiad.target_difficulty(0.5, 4, 8) == 6


def test_practice_page_loads(app, client):
    sign_in(app, client)
    r = client.get("/olympiad/IMO")
    assert r.status_code == 200 and b"Get feedback" in r.data


def test_correct_solution_raises_mastery(app, client, fake_ai):
    user = sign_in(app, client)
    p = a_problem()
    r = client.post("/olympiad/IMO/submit", data={"problem_id": p["id"], "solution": "Because of parity, n is even."})
    assert r.status_code == 200 and b"Correct" in r.data
    row = db.session.get(Mastery, (user.id, olympiad.skill_id("IMO", p["topic"])))
    assert row.p_known == pytest.approx(bkt.update(bkt.DEFAULT.init, True))


def test_partial_counts_as_not_yet_solved(app, client, fake_ai):
    user = sign_in(app, client)
    fake_ai["verdict"] = "partial"
    p = a_problem()
    client.post("/olympiad/IMO/submit", data={"problem_id": p["id"], "solution": "Some progress here."})
    assert db.session.get(Mastery, (user.id, olympiad.skill_id("IMO", p["topic"]))).p_known < bkt.DEFAULT.init


def test_hints_are_saved_once_and_revealed_one_at_a_time(app, client, fake_ai):
    sign_in(app, client)
    p = a_problem()
    client.post("/olympiad/IMO/hint", data={"problem_id": p["id"]})
    client.post("/olympiad/IMO/hint", data={"problem_id": p["id"]})
    r = client.get(f"/olympiad/IMO?problem={p['id']}")
    assert b"Hint 2:" in r.data and b"Hint 3:" not in r.data
    assert OlympiadHints.query.count() == 1 and fake_ai["calls"] == 1


def test_hinted_solve_does_not_change_mastery(app, client, fake_ai):
    sign_in(app, client)
    p = a_problem()
    client.post("/olympiad/IMO/hint", data={"problem_id": p["id"]})
    r = client.post("/olympiad/IMO/submit", data={"problem_id": p["id"], "solution": "Using the hint, parity works."})
    assert b"estimate didn" in r.data
    assert Mastery.query.count() == 0
    a = Attempt.query.one()  # the work is recorded, but not as mastery evidence
    assert a.module == "olympiad-hinted" and a.hints >= 1


def test_grader_outage_is_friendly(app, client, monkeypatch):
    sign_in(app, client)
    def down(*a, **k): raise AIUnavailable("down")
    monkeypatch.setattr(olympiad, "ask_json", down)
    r = client.post("/olympiad/IMO/submit", data={"problem_id": a_problem()["id"], "solution": "a real attempt"})
    assert r.status_code == 503


def test_problem_from_another_competition_is_rejected(app, client, fake_ai):
    sign_in(app, client)
    r = client.post("/olympiad/IPhO/submit", data={"problem_id": a_problem("IMO")["id"], "solution": "x" * 20})
    assert r.status_code == 400


def test_weird_grader_verdict_is_rejected(monkeypatch, app):
    monkeypatch.setattr(olympiad, "ask_json", lambda *a, **k: {"verdict": "amazing"})
    with pytest.raises(AIUnavailable):
        olympiad.grade(a_problem(), "anything")
