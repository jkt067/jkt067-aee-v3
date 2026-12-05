"""Features from the teaching studies: stuck detection, AP bursts, mistakes notebook, one-tap tutor requests."""
from aee import ap, coach, tutor
from aee.mastery import record_attempt
from aee.models import TutorSession, db
from tests.test_skeleton import app, client, sign_in  # noqa: F401


def bank_subject():
    subject = next(s for s, v in ap.bank().items() if len({p["skill_id"] for p in v}) > 1)
    return subject, ap.bank()[subject]


def wrong_letter(q):
    return next(L for L in "ABCD" if L != q["correct_answer"])


def test_three_misses_means_stuck_and_shows_worked_solutions(app, client):
    user = sign_in(app, client)
    subject, probs = bank_subject()
    skill = probs[0]["skill_id"]
    pool = [p for p in probs if p["skill_id"] == skill]
    for p in pool[:2]:
        record_attempt(user.id, "ap", skill, p["id"], False, choice=wrong_letter(p))
    assert not coach.is_stuck(user.id, skill)
    q = pool[2 % len(pool)]
    r = client.post(f"/ap/{subject}/answer", data={"item_id": q["id"], "choice": wrong_letter(q)})
    page = r.get_data(as_text=True)
    assert coach.is_stuck(user.id, skill)
    assert "clicking yet" in page and "How to get" in page and ">Next question<" not in page


def test_switching_approach_resets_and_snoozes(app, client):
    user = sign_in(app, client)
    subject, probs = bank_subject()
    skill = probs[0]["skill_id"]
    for p in probs[:3]:
        record_attempt(user.id, "ap", skill, p["id"], False)
    assert coach.is_stuck(user.id, skill)
    r = client.post("/review/switch", data={"skill_id": skill, "action": "move", "next": f"/ap/{subject}"})
    assert r.status_code == 302 and not coach.is_stuck(user.id, skill)
    page = client.get(f"/ap/{subject}?skill={skill}").get_data(as_text=True)
    item = page.split('name="item_id" value="')[1].split('"')[0]
    assert ap.lookup(item)["skill_id"] != skill  # snoozed unit isn't served even when asked for


def test_ap_rotates_after_a_burst(app):
    from aee.models import User
    db.session.add(User(id="b1", email="b@x.org", name="B"))
    db.session.commit()
    subject, probs = bank_subject()
    skill = probs[0]["skill_id"]
    for i in range(coach.BURST):
        record_attempt("b1", "ap", skill, f"x{i}", i % 2 == 0)
    picked, _ = ap.pick_skill("b1", subject)
    assert picked != skill


def test_mistakes_notebook_lists_and_clears(app, client):
    user = sign_in(app, client)
    subject, probs = bank_subject()
    q = probs[0]
    record_attempt(user.id, "ap", q["skill_id"], q["id"], False, choice=wrong_letter(q))
    page = client.get("/review/mistakes").get_data(as_text=True)
    assert q["prompt"][:30].replace("'", "&#39;") in page and "Retry" in page
    assert "1 mistake to fix" in client.get("/review/").get_data(as_text=True)
    r = client.post("/review/mistakes/answer", data={"item_id": q["id"], "choice": q["correct_answer"]})
    assert "Fixed" in r.get_data(as_text=True)
    assert "Nothing to fix" in client.get("/review/mistakes").get_data(as_text=True)


def test_quick_buttons_send_a_request(app, client, monkeypatch):
    user = sign_in(app, client)
    s = TutorSession(user_id=user.id, title="Cells", source_text="x" * 50,
                     concepts=[{"key": "osmosis", "name": "Osmosis", "summary": "s"}])
    db.session.add(s)
    db.session.commit()
    from aee.models import TutorMessage
    s.messages.append(TutorMessage(role="assistant", content="What is osmosis?"))
    s.messages.append(TutorMessage(role="user", content="water moving"))
    db.session.commit()
    sent = {}

    def fake_ask(system, history, **k):
        sent["last"] = history[-1]["content"]
        return "Here's a hint: think about concentration."
    monkeypatch.setattr(tutor, "ask", fake_ask)
    monkeypatch.setattr(tutor, "assess", lambda *a, **k: None)
    chat = client.get(f"/tutor/{s.id}").get_data(as_text=True)
    assert "Give me a hint" in chat and "Recap so far" in chat
    client.post(f"/tutor/{s.id}/message", data={"quick": "hint", "message": ""})
    assert "hint" in sent["last"] and "without giving away the answer" in sent["last"]


def test_step_back_points_to_shakiest_earlier_unit(app, client):
    user = sign_in(app, client)
    units = ap.skills_for("ap_chemistry")
    later, earlier = units[3][0], units[1][0]
    record_attempt(user.id, "ap", earlier, "e1", False)
    for i in range(3):
        record_attempt(user.id, "ap", units[0][0], f"s{i}", True)  # unit 1 solid-ish
    with app.test_request_context():
        step = coach.step_back(user.id, later)
        assert step and step["skill_id"] == earlier
        assert coach.step_back(user.id, units[0][0]) is None  # nothing before the first unit


def test_step_back_for_notes_uses_concept_order(app, client):
    user = sign_in(app, client)
    s = TutorSession(user_id=user.id, title="Cells", source_text="x" * 50,
                     concepts=[{"key": "membrane", "name": "Membrane"}, {"key": "diffusion", "name": "Diffusion"},
                               {"key": "osmosis", "name": "Osmosis"}])
    db.session.add(s)
    db.session.commit()
    with app.test_request_context():
        step = coach.step_back(user.id, f"tutor.{s.id}.osmosis")
    assert step["name"] in ("Membrane", "Diffusion") and f"/tutor/{s.id}" in step["url"]


def test_similar_question_offered_after_a_miss(app, client):
    user = sign_in(app, client)
    subject = "ap_chemistry"
    units = dict(ap.skills_for(subject))
    skill = next(sid for sid in units if sum(p["skill_id"] == sid for p in ap.bank()[subject]) >= 2)
    q = next(p for p in ap.bank()[subject] if p["skill_id"] == skill)
    page = client.post(f"/ap/{subject}/answer", data={"item_id": q["id"], "choice": wrong_letter(q)}).get_data(as_text=True)
    assert "Try a similar one now" in page


def test_again_requeues_the_idea(app, client):
    sign_in(app, client)
    with client.session_transaction() as sess:
        sess["review"] = {"kind": "Daily review", "queue": ["a", "b"], "i": 1, "right": 0, "back": "/", "item": None}
    client.post("/review/again")
    with client.session_transaction() as sess:
        assert sess["review"]["queue"] == ["a", "a", "b"] and sess["review"]["again"] == 1


def test_share_falls_back_to_other_checked_questions(app, client, monkeypatch):
    from aee import practice
    from aee.ai import AIUnavailable
    from aee.models import GeneratedQuestion, User
    db.session.add(User(id="owner", email="o@x.org", name="O"))
    s = TutorSession(user_id="owner", title="Cells", source_text="x" * 50, share_token="tok123",
                     concepts=[{"key": "a", "name": "A"}, {"key": "b", "name": "B"}, {"key": "c", "name": "C"}])
    db.session.add(s)
    db.session.commit()
    for k in ("a", "b", "c"):
        db.session.add(GeneratedQuestion(subject=f"tutor:{s.id}", skill_id=f"tutor.{s.id}.a", prompt=f"Question {k} here?",
                                         choices=["A) 1", "B) 2", "C) 3", "D) 4"], correct_answer="A", verified=True))
    db.session.commit()

    def flaky(sess, key, avoid):
        if key == "a":
            return next(g for g in GeneratedQuestion.query.all() if f"gen{g.id}" not in avoid)
        raise AIUnavailable("checker rejected everything")
    monkeypatch.setattr(practice, "notes_question", flaky)
    anon = app.test_client()
    seen = set()
    for _ in range(3):
        page = anon.get("/s/tok123/try").get_data(as_text=True)
        item = page.split('name="item_id" value="')[1].split('"')[0]
        assert item not in seen
        seen.add(item)
        anon.post("/s/tok123/answer", data={"item_id": item, "choice": "A"})
    assert "You got" in anon.get("/s/tok123").get_data(as_text=True)
