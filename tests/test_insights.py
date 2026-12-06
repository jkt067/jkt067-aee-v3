"""Learning from students' records: richer data, per-skill fitting, and the falls-short panel."""
import random

from aee import bkt, fit, insights
from aee.mastery import record_attempt
from aee.models import Attempt, SkillParams, User, db
from tests.test_skeleton import app, client, sign_in  # noqa: F401


def make_users(n):
    for i in range(n):
        db.session.add(User(id=f"u{i}", email=f"u{i}@x.org", name="S"))
    db.session.commit()


def test_attempt_saves_prediction_choice_and_time(app, client):
    from aee import ap
    sign_in(app, client)
    subject = next(s for s, v in ap.bank().items() if v)
    page = client.get(f"/ap/{subject}").get_data(as_text=True)
    item = page.split('name="item_id" value="')[1].split('"')[0]
    shown = page.split('name="shown_at" value="')[1].split('"')[0]
    client.post(f"/ap/{subject}/answer", data={"item_id": item, "choice": "C", "shown_at": str(int(shown) - 42)})
    a = Attempt.query.one()
    assert a.choice == "C" and 41 <= a.seconds <= 45
    d = bkt.DEFAULT
    assert abs(a.predicted - (d.init * (1 - d.slip) + (1 - d.init) * d.guess)) < 1e-9 and a.p_before == d.init


def test_fit_recovers_parameters_from_simulated_students():
    rng = random.Random(1)
    true = bkt.BKTParams(init=0.3, learn=0.2, guess=0.15, slip=0.1)
    seqs = []
    for _ in range(300):
        knows, seq = rng.random() < true.init, []
        for _ in range(8):
            seq.append(rng.random() < (1 - true.slip if knows else true.guess))
            knows = knows or rng.random() < true.learn
        seqs.append(seq)
    got, _ = fit.fit(seqs)
    assert abs(got.guess - 0.15) <= 0.05 and abs(got.slip - 0.1) <= 0.05 and abs(got.learn - 0.2) <= 0.1
    assert fit.log_loss(seqs, got) < fit.log_loss(seqs, bkt.DEFAULT)


def test_refit_uses_learned_numbers_once_enough_data(app):
    make_users(20)
    rng = random.Random(2)
    for i in range(20):
        for k in range(10):
            record_attempt(f"u{i}", "ap", "ap_chemistry.unit1", f"q{k}", rng.random() < 0.6)
    report = fit.refit()
    keys = {r["skill"] for r in report}
    assert "ap_chemistry.unit1" in keys and "family:ap" in keys
    assert fit.params_for("ap_chemistry.unit1") != bkt.DEFAULT
    assert fit.params_for("ap_chemistry.unit9") == fit.params_for("family:ap")  # borrows from the family
    assert fit.params_for("tutor.1.x") == bkt.DEFAULT


def test_refit_ignores_test_accounts_and_thin_skills(app):
    db.session.add(User(id="smoke-x", email="s@x.org", name="S"))
    db.session.commit()
    for k in range(200):
        record_attempt("smoke-x", "ap", "ap_biology.unit2", f"q{k}", True)
    assert fit.refit() == []
    assert SkillParams.query.count() == 0


def test_auc():
    assert insights.auc([0.9, 0.8, 0.2, 0.1], [1, 1, 0, 0]) == 1.0
    assert insights.auc([0.1, 0.2, 0.8, 0.9], [1, 1, 0, 0]) == 0.0
    assert insights.auc([0.5, 0.5], [1, 0]) == 0.5


def test_flags_trap_answer_and_bad_key(app):
    from aee import ap
    make_users(8)
    subject = next(s for s, v in ap.bank().items() if v)
    q = ap.bank()[subject][0]
    wrong = next(L for L in "ABCD" if L != q["correct_answer"])
    for i in range(8):
        db.session.add(Attempt(user_id=f"u{i}", module="ap", skill_id=q["skill_id"], item_id=q["id"],
                               correct=False, choice=wrong, p_before=0.9, predicted=0.8, seconds=20))
    db.session.commit()
    found = insights.question_problems()
    assert found and found[0]["item"] == q["id"]
    text = " ".join(found[0]["reasons"])
    assert "check the answer key" in text and f"picked {wrong}" in text


def test_stats_page_shows_falls_short_panel(app, client, monkeypatch):
    monkeypatch.setenv("ADMIN_EMAILS", "student@example.com")
    sign_in(app, client)
    page = client.get("/admin").get_data(as_text=True)
    assert "Where the app falls short" in page and "Questions to check" in page
