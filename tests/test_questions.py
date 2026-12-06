"""AI-written questions: checked by an independent solver, with feedback on each wrong choice."""
import pytest

from aee import questions
from aee.ai import AIUnavailable
from tests.test_skeleton import app, client, sign_in  # noqa: F401

GOOD = {"prompt": "N₂O₄ ⇌ 2NO₂ has K = 0.61. With Q = 0.40, which way does it shift?",
        "choices": ["A) Right, toward NO₂", "B) Left, toward N₂O₄", "C) No shift", "D) It depends on pressure only"],
        "correct_answer": "A", "explanation": "Q < K, so the forward reaction runs until Q = K.",
        "why_wrong": {"B": "That's the direction when Q > K.", "C": "Only when Q = K.", "A": "ignored: it's the key"}}


def fake(solver_answer, gen=GOOD, log=None):
    def call(system, prompt, **k):
        if system == questions.SOLVER_SYSTEM:
            if log is not None:
                log.append("solve")
            return {"answer": solver_answer, "only_one_correct": True, "clear": True}
        if log is not None:
            log.append("write")
        return dict(gen)
    return call


def test_question_passes_when_solver_agrees(monkeypatch):
    monkeypatch.setattr(questions, "ask_json", fake("A"))
    q = questions.write("sys", "req", where="test")
    assert q["verified"] and q["correct_answer"] == "A"
    assert q["why_wrong"] == {"B": "That's the direction when Q > K.", "C": "Only when Q = K."}


def test_wrong_key_is_never_served(monkeypatch):
    log = []
    monkeypatch.setattr(questions, "ask_json", fake("B", log=log))
    with pytest.raises(AIUnavailable):
        questions.write("sys", "req", where="test", tries=3)
    assert log.count("write") == 3


def test_self_correcting_explanation_rejected(monkeypatch):
    messy = {**GOOD, "explanation": "ΔH = 2648 − 3450. Wait: that gives −802, so the answer is A."}
    monkeypatch.setattr(questions, "ask_json", fake("A", gen=messy))
    with pytest.raises(AIUnavailable):
        questions.write("sys", "req", where="test")


def test_unverified_saved_questions_are_skipped(app, client, monkeypatch):
    from aee import ap
    from aee.models import GeneratedQuestion, db
    user = sign_in(app, client)
    monkeypatch.setattr(ap, "pick_skill", lambda u, s, p=None, a=frozenset(): ("ap_physics_2.feedback_loops", "Feedback loops"))
    db.session.add(GeneratedQuestion(subject="ap_physics_2", skill_id="ap_physics_2.feedback_loops", prompt="Old unchecked question here",
                                     choices=["A) a", "B) b", "C) c", "D) d"], correct_answer="B", verified=False))
    db.session.commit()
    monkeypatch.setattr(questions, "ask_json", fake("A"))
    q = ap.next_question(user.id, "ap_physics_2")
    assert q["prompt"] == GOOD["prompt"]


def test_wrong_pick_shows_why(app, client, monkeypatch):
    from aee import ap
    sign_in(app, client)
    monkeypatch.setattr(ap, "pick_skill", lambda u, s, p=None, a=frozenset(): ("ap_physics_2.feedback_loops", "Feedback loops"))
    monkeypatch.setattr(questions, "ask_json", fake("A"))
    page = client.get("/ap/ap_physics_2").get_data(as_text=True)
    item = page.split('name="item_id" value="')[1].split('"')[0]
    r = client.post("/ap/ap_physics_2/answer", data={"item_id": item, "choice": "B"}).get_data(as_text=True)
    assert "The answer is A" in r and "Why not B: That&#39;s the direction when Q &gt; K." in r


def test_bank_question_not_repeated_back_to_back(app, client, monkeypatch):
    from aee import ap
    from aee.mastery import record_attempt
    user = sign_in(app, client)
    subject = next(s for s, v in ap.bank().items() if v)
    skill = ap.bank()[subject][0]["skill_id"]
    pool = [p for p in ap.bank()[subject] if p["skill_id"] == skill]
    for p in pool:
        record_attempt(user.id, "ap", skill, p["id"], False)
    monkeypatch.setattr(questions, "ask_json", fake("A"))
    q = ap.next_question(user.id, subject, skill)
    assert q["item_id"].startswith("gen")


def test_duplicate_choices_rejected(monkeypatch):
    dup = {**GOOD, "choices": ["A) 1/2", "B) 4", "C) 1 / 2", "D) 2"]}
    monkeypatch.setattr(questions, "ask_json", fake("A", gen=dup))
    with pytest.raises(AIUnavailable):
        questions.write("sys", "req", where="test")


def test_inaccurate_feedback_rejected(monkeypatch):
    def call(system, prompt, **k):
        if system == questions.SOLVER_SYSTEM:
            return {"answer": "A", "only_one_correct": True, "clear": True}
        if system == questions.FEEDBACK_CHECK_SYSTEM:
            return {"accurate": False, "problem": "wrong formula"}
        return dict(GOOD)
    monkeypatch.setattr(questions, "ask_json", call)
    with pytest.raises(AIUnavailable):
        questions.write("sys", "req", where="test")


def test_bank_has_no_duplicate_choices_and_full_feedback():
    from aee import ap
    for problems in ap.bank().values():
        for p in problems:
            bodies = [c[3:].replace(" ", "") for c in p["choices"]]
            assert len(set(bodies)) == 4, p["id"]
            assert set(p.get("why_wrong", {})) == set("ABCD") - {p["correct_answer"]}, p["id"]
            assert "Wait" not in p["explanation"], p["id"]


def test_ap_falls_back_to_checked_question_when_writer_fails(app, client, monkeypatch):
    from aee import ap
    from aee.mastery import record_attempt
    from aee.models import GeneratedQuestion, db
    user = sign_in(app, client)
    monkeypatch.setattr(ap, "pick_skill", lambda u, s, p=None, a=frozenset(): ("ap_physics_2.feedback_loops", "Feedback loops"))
    old = GeneratedQuestion(subject="ap_physics_2", skill_id="ap_physics_2.other", prompt="A checked question from another unit",
                            choices=["A) a", "B) b", "C) c", "D) d"], correct_answer="A", verified=True)
    db.session.add(old)
    db.session.commit()
    monkeypatch.setattr(questions, "ask_json", fake("C"))  # solver always disagrees
    q = ap.next_question(user.id, "ap_physics_2")
    assert q["item_id"] == f"gen{old.id}"


def test_follow_up_continues_in_chat(app, client):
    from aee.models import TutorSession, db
    user = sign_in(app, client)
    s = TutorSession(user_id=user.id, title="Cells", source_text="x" * 50,
                     concepts=[{"key": "osmosis", "name": "Osmosis", "summary": "s"}])
    db.session.add(s)
    db.session.commit()
    r = client.post(f"/tutor/{s.id}/continue", data={"question": "Why doesn't a plant cell burst?"})
    assert r.status_code == 302
    assert "Why doesn&#39;t a plant cell burst?" in client.get(f"/tutor/{s.id}").get_data(as_text=True)


def test_tutor_prompt_states_help_language_first():
    from types import SimpleNamespace
    from aee.tutor import tutor_system_prompt
    s = SimpleNamespace(concepts=[{"key": "k", "name": "K"}], source_text="notes")
    prompt = tutor_system_prompt(s, SimpleNamespace(help_language="Spanish"))
    assert prompt.startswith("The student asked for help in Spanish")


def test_tutor_outage_offers_practice_that_still_works(app, client, monkeypatch):
    from aee import tutor
    from aee.ai import AIUnavailable
    from aee.models import TutorSession, db
    user = sign_in(app, client)
    s = TutorSession(user_id=user.id, title="Cells", source_text="x" * 50,
                     concepts=[{"key": "osmosis", "name": "Osmosis", "summary": "s"}])
    db.session.add(s)
    db.session.commit()

    def down(*a, **k):
        raise AIUnavailable("credit balance is too low")
    monkeypatch.setattr(tutor, "ask", down)
    r = client.post(f"/tutor/{s.id}/message", data={"message": "what is osmosis"})
    page = r.get_data(as_text=True)
    assert r.status_code == 503 and "AP practice" in page and "what is osmosis" in page


def test_cost_math():
    from aee.ai import CAREFUL, dollars
    # 5,000 cached prompt tokens read + 200 new + 250 out on Sonnet
    assert round(dollars(CAREFUL, 200, 250, 0, 5000), 5) == round((200 * 3 + 250 * 15 + 5000 * 0.3) / 1e6, 5)
