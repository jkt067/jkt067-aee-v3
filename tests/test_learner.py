"""Open learner model: evidence behind each estimate, and the How-you-learn page."""
from aee import ap, learner
from aee.mastery import record_attempt
from tests.test_skeleton import app, client, sign_in  # noqa: F401


def subject_and_q():
    subject = next(s for s, v in ap.bank().items() if v)
    return subject, ap.bank()[subject][0]


def test_evidence_explains_each_answer(app, client):
    user = sign_in(app, client)
    subject, q = subject_and_q()
    record_attempt(user.id, "ap", q["skill_id"], q["id"], True, choice=q["correct_answer"], seconds=12)
    record_attempt(user.id, "ap", q["skill_id"], q["id"], False, choice="Z", seconds=3)
    e = learner.evidence(user.id, q["skill_id"])
    assert e["total"] == 2 and e["answers"][0]["after"] > e["answers"][0]["before"]
    assert e["answers"][1]["after"] < e["answers"][1]["before"]
    page = client.get(f"/review/idea?skill={q['skill_id']}").get_data(as_text=True)
    assert "Why it says" in page and "strong evidence" in page and "Bayesian Knowledge Tracing" in page


def test_slip_explained_when_solid(app):
    from types import SimpleNamespace
    a = SimpleNamespace(module="ap", correct=False)
    assert "slip" in learner.why(a, 0.96, 0.9)


def test_profile_speed_and_fixed_mistakes(app, client):
    user = sign_in(app, client)
    subject, q = subject_and_q()
    for i in range(6):
        record_attempt(user.id, "ap", q["skill_id"], f"f{i}", i == 0, seconds=3)
    for i in range(6):
        record_attempt(user.id, "ap", q["skill_id"], f"s{i}", True, seconds=30)
    record_attempt(user.id, "ap", q["skill_id"], "f1", True, seconds=20)  # fixes an earlier miss
    p = learner.profile(user.id)
    assert p["fast"]["right"] < p["fast"]["slow_right"] and p["mistakes_fixed"] == 1
    page = client.get("/review/me").get_data(as_text=True)
    assert "Speed" in page and "Slowing down is paying off" in page


def test_unknown_idea_404(app, client):
    sign_in(app, client)
    assert client.get("/review/idea?skill=nope.x").status_code == 404
