"""Weak-spot review across modules, and the governance check on AI replies."""
from aee import ap, governance, olympiad
from aee.mastery import record_attempt
from aee.models import GovernanceLog, Mastery, db
from tests.test_skeleton import app, client, sign_in  # noqa: F401


def test_weak_spots_are_sorted_and_link_to_practice(app, client):
    user = sign_in(app, client)
    calc = ap.skills_for("ap_calculus_ab")[0][0]
    topic = olympiad.topics("IMO")[0]
    record_attempt(user.id, "ap", calc, "x", True)                                    # about 0.55
    record_attempt(user.id, "olympiad", olympiad.skill_id("IMO", topic), "y", False)  # about 0.18
    r = client.get("/review/")
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert html.index(topic) < html.index("AP Calculus AB")  # weakest first
    assert f"/olympiad/IMO?topic=" in html and f"skill={calc}" in html


def test_mastered_and_untouched_skills_are_not_weak_spots(app, client):
    user = sign_in(app, client)
    calc = ap.skills_for("ap_calculus_ab")[0][0]
    db.session.add(Mastery(user_id=user.id, skill_id=calc, p_known=0.99, attempts=5))
    db.session.commit()
    assert b"No weak spots yet" in client.get("/review/").data


def test_dashboard_shows_up_next(app, client):
    user = sign_in(app, client)
    record_attempt(user.id, "ap", ap.skills_for("ap_chemistry")[0][0], "x", False)
    r = client.get("/dashboard")
    assert b"Daily review" in r.data and b"AP Chemistry" in r.data


def test_ap_skill_link_practices_that_skill(app, client):
    sign_in(app, client)
    skills = ap.skills_for("ap_calculus_ab")
    target_id, target_name = skills[-1]
    r = client.get(f"/ap/ap_calculus_ab?skill={target_id}")
    assert target_name.encode() in r.data


def test_authority_claims_are_rewritten_and_logged(app):
    out = governance.review("Great job, you've mastered this! You're ready for the test.", "u1", "tutor")
    assert "mastered" not in out and "ready for the test" not in out
    log = GovernanceLog.query.one()
    assert log.original.startswith("Great job") and len(log.rewrites) == 2


def test_deficit_framing_is_flagged(app):
    governance.review("Students like you often struggle with this.", "u1", "tutor")
    assert GovernanceLog.query.one().flags


def test_clean_text_is_untouched_and_not_logged(app):
    text = "Good reasoning. Where do the light reactions happen?"
    assert governance.review(text) == text
    assert GovernanceLog.query.count() == 0
