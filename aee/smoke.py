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
from .models import Attempt, Feedback, GovernanceLog, Mastery, Test, TutorSession, User, db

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

    live_site_checks()
    google_handoff_check(app)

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

    deep_scenarios(app, c, db_do)

    r = c.get("/review/")
    check("review page shows weak spots", r.status_code == 200 and b"Practice" in r.data)
    r = c.get("/dashboard")
    check("dashboard shows daily review", r.status_code == 200 and b"Daily review" in r.data)

    c.post("/feedback", data={"message": "smoke test feedback"})
    n = db_do(lambda: Feedback.query.filter_by(user_id=TEST_USER).count())
    check("feedback saves", n == 1)

    check("unknown page gives friendly 404", c.get("/definitely-not-a-page").status_code == 404)

    db_do(cleanup)
    passed = sum(results)
    print(f"[SMOKE] {passed}/{len(results)} checks passed", flush=True)
    return 0 if all(results) else 1


BROWSER = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36 AEE-smoke-check", "Accept": "text/html,application/xhtml+xml"}
SITE = "https://aiequityengine.org"


def live_site_checks():
    """Hit the real public domain the way a browser would."""
    import requests
    for path, want, must_contain in [("/", 200, b"Sign in with Google"), ("/health", 200, b'"ok"'),
                                     ("/static/style.css", 200, b"--hl"), ("/wp-login.php", 404, b"Page not found"),
                                     ("/dashboard", 302, b"")]:
        try:
            t = time.time()
            r = requests.get(SITE + path, timeout=20, allow_redirects=False, headers=BROWSER)
            check(f"live site {path} -> {want}", r.status_code == want and must_contain in r.content,
                  f"got {r.status_code}, {time.time() - t:.2f}s")
        except Exception as exc:
            check(f"live site {path} -> {want}", False, str(exc)[:120])


def google_handoff_check(app):
    """Sign-in step 1: we send the browser to Google with the right redirect address,
    and Google accepts it (no redirect_uri_mismatch / invalid_client error page)."""
    import requests
    from urllib.parse import parse_qs, urlparse
    c = app.test_client()
    r = c.get("/auth/login")
    loc = r.headers.get("Location", "")
    q = parse_qs(urlparse(loc).query)
    redirect_uri = (q.get("redirect_uri") or [""])[0]
    check("sign-in sends browser to Google", r.status_code == 302 and "accounts.google.com" in loc,
          f"redirect_uri={redirect_uri}")
    check("sign-in returns to the live domain", redirect_uri.startswith(SITE + "/auth/"), redirect_uri)
    if "accounts.google.com" in loc:
        try:
            g = requests.get(loc, timeout=20, headers=BROWSER)
            body = g.text.lower()
            bad = [e for e in ("redirect_uri_mismatch", "invalid_client", "deleted_client", "unauthorized_client")
                   if e in body]
            check("Google accepts our sign-in request", g.status_code == 200 and not bad,
                  f"status {g.status_code}{', errors: ' + ', '.join(bad) if bad else ''}")
        except Exception as exc:
            check("Google accepts our sign-in request", False, str(exc)[:120])


def tiny_pdf(text: str) -> bytes:
    """A minimal one-page PDF with real extractable text (no extra libraries needed)."""
    lines = [text[i:i + 80] for i in range(0, len(text), 80)]
    ops = "BT /F1 11 Tf 50 750 Td 14 TL " + " ".join(
        "(" + ln.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)") + ") '" for ln in lines) + " ET"
    objs = ["<< /Type /Catalog /Pages 2 0 R >>", "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R "
            "/Resources << /Font << /F1 5 0 R >> >> >>",
            f"<< /Length {len(ops)} >>\nstream\n{ops}\nendstream",
            "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    out, offsets = "%PDF-1.4\n", []
    for i, o in enumerate(objs, 1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n{o}\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n" + "".join(f"{o:010d} 00000 n \n" for o in offsets)
    out += f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF"
    return out.encode("latin-1")


def deep_scenarios(app, c, db_do):
    import io
    from .ap import bank, skills_for
    from .models import GovernanceLog, OlympiadHints, TutorSession

    # A. Mastery climbs to "likely mastered" after repeated correct answers, then practice moves on
    p0 = bank()["ap_calculus_ab"][0]
    for _ in range(4):
        c.post("/ap/ap_calculus_ab/answer", data={"item_id": p0["id"], "choice": p0["correct_answer"]})
    p = db_do(lambda: db.session.get(Mastery, (TEST_USER, p0["skill_id"])).p_known)
    check("4 right answers reach mastery", p >= bkt.MASTERY_THRESHOLD, f"p_known {p:.3f}")
    r = c.get("/ap/ap_calculus_ab")
    skill_name = dict(skills_for("ap_calculus_ab"))[p0["skill_id"]]
    check("practice moves off a mastered unit", r.status_code == 200 and skill_name.encode() not in r.data)

    # B. Real PDF upload through the tutor
    pdf = tiny_pdf("Newton's first law says an object keeps its velocity unless a net force acts on it. "
                   "The second law says net force equals mass times acceleration, F = ma. The third law says "
                   "forces come in equal and opposite pairs acting on different objects. Friction is a force "
                   "that opposes sliding between surfaces, and its size depends on the normal force.")
    r = c.post("/tutor/new", data={"file": (io.BytesIO(pdf), "physics notes.pdf")}, content_type="multipart/form-data")
    sessions = db_do(lambda: [(x.id, x.title, len(x.concepts)) for x in
                              TutorSession.query.filter_by(user_id=TEST_USER).order_by(TutorSession.id).all()])
    check("PDF upload is read and studied", r.status_code == 302 and sessions and sessions[-1][2] >= 3,
          f"'{sessions[-1][1] if sessions else ''}', {sessions[-1][2] if sessions else 0} concepts")

    # C. Multi-turn tutoring: a clearly correct answer should get tracked by BKT
    if sessions:
        sid = sessions[-1][0]
        turns = ["It's about Newton's three laws of motion.",
                 "The second law: net force equals mass times acceleration, so F = ma.",
                 "If I push a wall, the wall pushes back on me with an equal and opposite force."]
        for msg in turns:
            c.post(f"/tutor/{sid}/message", data={"message": msg})
        n = db_do(lambda: Attempt.query.filter(Attempt.user_id == TEST_USER,
                                               Attempt.skill_id.like(f"tutor.{sid}.%")).count())
        msgs = db_do(lambda: len(db.session.get(TutorSession, sid).messages))
        check("3-turn tutoring conversation is saved", msgs == 7, f"{msgs} messages")
        check("tutor tracks answers for BKT", n >= 1, f"{n} tracked answers")

    # D. All three hints, saved once
    r = c.get("/olympiad/IPhO")
    m = re.search(r'name="problem_id" value="([^"]+)"', r.get_data(as_text=True))
    if m:
        pid = m.group(1)
        for _ in range(3):
            c.post("/olympiad/IPhO/hint", data={"problem_id": pid})
        r = c.get(f"/olympiad/IPhO?problem={pid}")
        check("all 3 olympiad hints show", b"Hint 3:" in r.data and b"Show hint" not in r.data)
        saved = db_do(lambda: OlympiadHints.query.filter_by(problem_id=pid).count())
        check("hints generated once and saved", saved == 1)

    # E. Privacy: a second student can't see the first student's tutor session
    other = "smoke-test-user-2"
    def add_other():
        if not db.session.get(User, other):
            db.session.add(User(id=other, email="smoke2@aee.invalid", name="Other"))
            db.session.commit()
    db_do(add_other)
    c2 = app.test_client()
    with c2.session_transaction() as s2:
        s2["_user_id"] = other
        s2["_fresh"] = True
    if sessions:
        check("other students get 404 on your session", c2.get(f"/tutor/{sessions[-1][0]}").status_code == 404)
    check("other student's review page is empty", b"No weak spots yet" in c2.get("/review/").data)

    # F. Every link on the review page works
    html = c.get("/review/").get_data(as_text=True)
    links = sorted(set(re.findall(r'href="(/(?:ap|tutor|olympiad)/[^"]+)"', html)))
    bad = [l for l in links if c.get(l.replace("&amp;", "&")).status_code != 200]
    check("every review link opens practice", links and not bad, f"{len(links)} links, {len(bad)} broken")

    # H. Test countdown: create a test on the uploaded notes, run today's session with a real question
    from datetime import date, timedelta
    if sessions:
        sid = sessions[-1][0]
        r = c.post("/tests/new", data={"name": "Physics quiz", "date": (date.today() + timedelta(days=3)).isoformat(),
                                       "notes": str(sid)})
        check("test countdown is created", r.status_code == 302 and "/tests/" in r.headers.get("Location", ""))
        if r.status_code == 302:
            page = c.get(r.headers["Location"])
            check("test page shows countdown and ideas", b"days left" in page.data and b"Estimated readiness" in page.data)
            tid = r.headers["Location"].rstrip("/").split("/")[-1]
            c.get(f"/tests/{tid}/session")
            t = time.time()
            q = c.get("/review/question")
            iid = item_id(q.get_data(as_text=True))
            check("test session serves a question on the notes", q.status_code == 200 and bool(iid),
                  f"{time.time() - t:.1f}s")
            if iid:
                r = c.post("/review/answer", data={"item_id": iid, "choice": "A"})
                check("test session grades the answer", r.status_code == 200 and (b"Correct" in r.data or b"Not quite" in r.data))
                r2 = c.post("/review/answer", data={"item_id": iid, "choice": "A"})
                check("double-submit doesn't double count", r2.status_code == 302)
            check("dashboard shows the countdown", b"Physics quiz" in c.get("/dashboard").data)

    # I. Daily review across everything practiced
    c.get("/review/daily")
    q = c.get("/review/question")
    check("daily review serves a question", q.status_code == 200 and (bool(item_id(q.get_data(as_text=True)))
                                                                      or b"Done for today" in q.data))

    # J. Share: anonymous classmate tries 3 questions, then saves as a signed-in student
    if sessions:
        sid = sessions[-1][0]
        c.post(f"/tutor/{sid}/share")
        token = db_do(lambda: db.session.get(TutorSession, sid).share_token)
        anon = app.test_client()
        check("share link opens for someone signed out", token and b"No account needed" in anon.get(f"/s/{token}").data)
        right = 0
        for n in range(3):
            q = anon.get(f"/s/{token}/try")
            iid = item_id(q.get_data(as_text=True))
            if not iid:
                break
            a = anon.post(f"/s/{token}/answer", data={"item_id": iid, "choice": "B"})
            right += a.status_code == 200
        check("signed-out classmate answers 3 questions", right == 3, f"{right} answered")
        check("share page shows their score", b"You got" in anon.get(f"/s/{token}").data)
        with anon.session_transaction() as sa:
            sa["_user_id"] = other
            sa["_fresh"] = True
        anon.get(f"/s/{token}/save")
        copies = db_do(lambda: TutorSession.query.filter_by(user_id=other, shared_from=sid).count())
        check("classmate saves a copy to their account", copies == 1)

    # K. Explain it back, graded by Sonnet
    if sessions:
        sid, key = sessions[-1][0], db_do(lambda: db.session.get(TutorSession, sessions[-1][0]).concepts[0]["key"])
        t = time.time()
        r = c.post(f"/tutor/{sid}/explain/{key}", data={
            "explanation": "Newton's second law says the net force on an object equals its mass times its "
                           "acceleration, so a bigger net force on the same mass gives a bigger acceleration."})
        check("explain-it-back gives feedback", r.status_code == 200 and b"class=\"verdict" in r.data,
              f"{time.time() - t:.1f}s")

    # L. Help language: tutor answers in Spanish when chosen
    if sessions:
        sid = sessions[-1][0]
        c.post("/settings", data={"help_language": "Spanish"})
        c.post(f"/tutor/{sid}/message", data={"message": "No entiendo la segunda ley."})
        reply = db_do(lambda: db.session.get(TutorSession, sid).messages[-1].content.lower())
        spanish = sum(w in reply for w in (" la ", " el ", " que ", " es ", " de ", "¿"))
        check("tutor replies in the chosen language", spanish >= 3, reply[:80])
        c.post("/settings", data={"help_language": "English"})

    check("stats page hidden from students", c.get("/admin").status_code == 404)

    # G. Logout really logs out
    c3 = app.test_client()
    with c3.session_transaction() as s3:
        s3["_user_id"] = TEST_USER
        s3["_fresh"] = True
    c3.get("/auth/logout")
    check("sign out ends the session", c3.get("/dashboard").status_code == 302)

    n = db_do(lambda: GovernanceLog.query.filter_by(user_id=TEST_USER).count())
    print(f"[SMOKE] governance changed or flagged {n} AI replies this run", flush=True)


def cleanup():
    for uid in (TEST_USER, "smoke-test-user-2"):
        for ts in TutorSession.query.filter_by(user_id=uid).all():
            from .models import GeneratedQuestion
            GeneratedQuestion.query.filter_by(subject=f"tutor:{ts.id}").delete()
            db.session.delete(ts)
        for model in (Attempt, Mastery, Feedback, GovernanceLog, Test):
            model.query.filter_by(user_id=uid).delete()
        User.query.filter_by(id=uid).delete()
    db.session.commit()


if __name__ == "__main__":
    import os
    # Weekly: learn BKT numbers from real students' answers (no AI calls, no cost).
    try:
        from . import create_app as _create, fit as _fit
        with _create().app_context():
            for r in _fit.refit():
                print(f"[FIT] {r}", flush=True)
            print("[FIT] refit done", flush=True)
    except Exception as exc:
        print(f"[FIT] refit failed: {exc}", flush=True)
    if os.environ.get("RUN_REPLAY"):
        # Real students' records replayed through the live code and database. No AI calls.
        from .replay import run as replay
        result, _ = replay(limit=int(os.environ.get("REPLAY_LIMIT") or 0) or None)
        sys.exit(1 if result["http errors"] or result["grade mismatches"]
                 or result["exact same question as the one just answered"] else 0)
    if os.environ.get("RUN_SIM"):
        from .simulate import run as simulate
        simulate(os.environ.get("SIM_ONLY") or None)
        sys.exit(0)
    sys.exit(run())
