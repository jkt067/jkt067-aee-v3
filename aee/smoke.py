"""End-to-end smoke test against the REAL database and REAL Claude.

Runs as a separate Railway cron service (`python -m aee.smoke`), so the whole
app can be checked without anyone signing in by hand. It signs in as a
dedicated test user directly (no Google needed), clicks through every page a
student would use, prints PASS/FAIL for each step, then deletes the test
user's data. Exit code is 0 only if every check passed.
"""
import re
import sys
import time

from . import bkt, create_app
from .models import Attempt, Feedback, GovernanceLog, Mastery, TutorSession, User, db

TEST_USER = "smoke-test-user"
results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(f"[SMOKE] {'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""), flush=True)
    return ok


def item_id(html):
    m = re.search(r'name="item_id" value="([^"]+)"', html)
    return m.group(1) if m else None


def run():
    """Requests run OUTSIDE a long-lived app context on purpose: Flask shares `g`
    across requests inside one context, which would cache the logged-out user."""
    app = create_app()
    app.config["SESSION_COOKIE_SECURE"] = False  # the test client talks plain http
    from .ap import lookup

    def db_do(fn):
        with app.app_context():
            return fn()

    def setup():
        cleanup()
        db.session.add(User(id=TEST_USER, email="smoke@aee.invalid", name="Smoke Test"))
        db.session.commit()
    db_do(setup)

    c = app.test_client()
    r = c.get("/health")
    check("health: app + database", r.status_code == 200, r.get_data(as_text=True).strip())
    check("logged-out dashboard redirects to sign-in", c.get("/dashboard").status_code == 302)

    c = app.test_client()
    with c.session_transaction() as s:
        s["_user_id"] = TEST_USER
        s["_fresh"] = True

    check("dashboard loads", c.get("/dashboard").status_code == 200)
    check("AP subject list loads", c.get("/ap/").status_code == 200)

    # Hand-written question bank
    r = c.get("/ap/ap_chemistry")
    iid = item_id(r.get_data(as_text=True))
    check("AP bank question loads", r.status_code == 200 and bool(iid), f"item {iid}")
    if iid:
        q = db_do(lambda: lookup(iid))
        r = c.post("/ap/ap_chemistry/answer", data={"item_id": iid, "choice": q["correct_answer"]})
        p = db_do(lambda: (db.session.get(Mastery, (TEST_USER, q["skill_id"])) or Mastery(p_known=-1)).p_known)
        check("AP correct answer saves and raises mastery",
              r.status_code == 200 and p > bkt.DEFAULT.init, f"p_known {p:.3f}")

    # AI-written question (calls Claude the first time for each skill)
    t = time.time()
    r = c.get("/ap/ap_biology")
    iid = item_id(r.get_data(as_text=True))
    check("AP AI-written question loads", r.status_code == 200 and bool(iid),
          f"status {r.status_code}, {time.time() - t:.1f}s")
    if iid:
        q = db_do(lambda: lookup(iid))
        wrong = next(L for L in "ABCD" if L != q["correct_answer"])
        r = c.post("/ap/ap_biology/answer", data={"item_id": iid, "choice": wrong})
        check("AP wrong answer is graded", r.status_code == 200 and b"Not quite" in r.data)

    # Socratic tutor (two real Claude calls: concepts, then a tutoring reply)
    material = ("Photosynthesis is how plants turn light into chemical energy. In the light "
                "reactions, which happen in the thylakoid membranes, chlorophyll absorbs light and "
                "water is split, releasing oxygen and producing ATP and NADPH. In the Calvin cycle, "
                "which happens in the stroma, the plant uses that ATP and NADPH to fix carbon "
                "dioxide into sugar. Without light, the Calvin cycle soon stops, because it runs "
                "out of ATP and NADPH from the light reactions.")
    t = time.time()
    r = c.post("/tutor/new", data={"text": material})
    sess = db_do(lambda: [(x.id, len(x.concepts)) for x in TutorSession.query.filter_by(user_id=TEST_USER)])
    check("tutor reads material and finds concepts", r.status_code == 302 and sess and sess[0][1] >= 3,
          f"{sess[0][1] if sess else 0} concepts, {time.time() - t:.1f}s")
    if sess:
        sid = sess[0][0]
        t = time.time()
        r = c.post(f"/tutor/{sid}/message",
                   data={"message": "It's about plants using light to make sugar, and the light reactions make ATP."})
        reply = db_do(lambda: db.session.get(TutorSession, sid).messages[-1].content)
        check("tutor replies to a student message", r.status_code == 302 and len(reply) > 20,
              f"{time.time() - t:.1f}s")
        check("tutor reply has no leftover tracking tag", "<assess" not in reply)
        print("[SMOKE] sample tutor reply: " + reply.replace("\n", " ")[:400], flush=True)
        check("tutor chat page loads", c.get(f"/tutor/{sid}").status_code == 200)

    # Olympiad: problem page, a real hint, and a real graded solution
    r = c.get("/olympiad/IMO")
    m = re.search(r'name="problem_id" value="([^"]+)"', r.get_data(as_text=True))
    check("olympiad problem loads", r.status_code == 200 and bool(m))
    if m:
        pid = m.group(1)
        t = time.time()
        c.post("/olympiad/IMO/hint", data={"problem_id": pid})
        r = c.get(f"/olympiad/IMO?problem={pid}")
        check("olympiad hint 1 shows", b"Hint 1:" in r.data, f"{time.time() - t:.1f}s")
        t = time.time()
        r = c.post("/olympiad/IMO/submit", data={
            "problem_id": pid, "solution": "I think the answer is 2 because small cases suggest it, but I did not prove it."})
        verdict = re.search(r'class="verdict (\w+)"', r.get_data(as_text=True))
        check("olympiad solution is graded", r.status_code == 200 and bool(verdict),
              f"{verdict.group(1) if verdict else 'no verdict'}, {time.time() - t:.1f}s")

    r = c.get("/review/")
    check("review page shows weak spots", r.status_code == 200 and b"Practice" in r.data)
    r = c.get("/dashboard")
    check("dashboard shows Up next", r.status_code == 200 and b"Up next" in r.data)

    c.post("/feedback", data={"message": "smoke test feedback"})
    n = db_do(lambda: Feedback.query.filter_by(user_id=TEST_USER).count())
    check("feedback saves", n == 1)

    check("unknown page gives friendly 404", c.get("/definitely-not-a-page").status_code == 404)

    db_do(cleanup)
    passed = sum(results)
    print(f"[SMOKE] {passed}/{len(results)} checks passed", flush=True)
    return 0 if all(results) else 1


def cleanup():
    for ts in TutorSession.query.filter_by(user_id=TEST_USER).all():
        db.session.delete(ts)  # also deletes its messages
    for model in (Attempt, Mastery, Feedback, GovernanceLog):
        model.query.filter_by(user_id=TEST_USER).delete()
    User.query.filter_by(id=TEST_USER).delete()
    db.session.commit()


if __name__ == "__main__":
    sys.exit(run())
