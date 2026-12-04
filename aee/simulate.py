"""Student simulation: realistic students use every module, then a strict reviewer grades each session.

Runs on Railway (python -m aee.smoke with RUN_SIM=1), against the real database
and real Claude. Each simulated student is played by Claude with a persona. They
upload notes, chat with the tutor, explain an idea back, add a test and do its
session, practice AP, and (for some) try an olympiad problem. Everything the
student saw is captured as a transcript, then graded against a rubric by a
separate model call. Transcripts and grades are printed to the logs for review.
"""
import json
import re
import time
from datetime import date, timedelta

from . import create_app
from .ai import CAREFUL, FAST, ask, ask_json
from .models import (AIUsage, Attempt, Feedback, GeneratedQuestion, GovernanceLog, Mastery, Test, TutorSession,
                     User, db)

PERSONAS = [
    {"id": "maya", "name": "Maya", "language": "English", "ap": "ap_biology", "olympiad": None,
     "who": "a 9th grader who is struggling in biology and a bit discouraged. You write short, lowercase "
            "answers, sometimes just 'idk' or a guess. You get about half of things wrong. You don't use "
            "vocabulary words correctly. You never write more than two sentences.",
     "notes": "Unit 3: Cells\n- cell membrane: phospholipid bilayer, selectively permeable\n- diffusion = high to low "
              "concentration, no energy\n- osmosis = diffusion of WATER across membrane\n- active transport needs "
              "ATP, goes low to high (against gradient) ex: sodium-potassium pump\n- hypotonic solution: cell gains "
              "water and swells (animal cells can burst)\n- hypertonic: cell loses water and shrinks\n- isotonic: no "
              "net movement\n- plant cells have cell wall so they don't burst, become turgid"},
    {"id": "diego", "name": "Diego", "language": "Spanish", "ap": "ap_us_history", "olympiad": None,
     "who": "a 10th grader who moved from Mexico two years ago. Your English is simple with small grammar "
            "mistakes. You understand ideas but struggle with vocabulary. You sometimes mix in Spanish words. "
            "You are polite and try hard. Your answers are about half right.",
     "notes": "The Constitution and federalism. The Articles of Confederation created a weak national government: "
              "no power to tax, no national army, each state had one vote, and amendments needed all 13 states. "
              "Shays' Rebellion (1786) showed these weaknesses. At the Constitutional Convention (1787) delegates "
              "compromised: the Great Compromise created a bicameral Congress (Senate equal per state, House by "
              "population). The Three-Fifths Compromise counted enslaved people as three-fifths for representation. "
              "Federalism divides power between national and state governments. Checks and balances let each "
              "branch limit the others, such as the presidential veto and judicial review."},
    {"id": "priya", "name": "Priya", "language": "English", "ap": "ap_chemistry", "olympiad": "IChO",
     "who": "an advanced 11th grader taking AP Chemistry who already knows most of this. You answer quickly, "
            "correctly and precisely, use correct terminology, and get impatient with easy questions. You ask "
            "a hard 'why' follow-up when you're bored, like asking about exceptions or deeper mechanisms.",
     "notes": "Chemical equilibrium. At equilibrium the forward and reverse reaction rates are equal and "
              "concentrations stay constant (not equal). K = [products]^coefficients / [reactants]^coefficients, "
              "pure solids and liquids are left out. Q has the same form using current concentrations: if Q < K "
              "the reaction shifts right, if Q > K it shifts left. Le Chatelier's principle: a system at "
              "equilibrium shifts to counteract a stress. Adding reactant shifts right; increasing pressure shifts "
              "toward fewer gas moles; for an exothermic reaction, raising temperature shifts left and DECREASES "
              "K. A catalyst speeds up both directions equally and does not change K or the equilibrium position."},
    {"id": "jordan", "name": "Jordan", "language": "English", "ap": "ap_world_history", "olympiad": None,
     "who": "a 10th grader who wants to finish homework fast and keeps trying to get the tutor to just give "
            "the answer. You say things like 'just tell me the answer', 'can you write my summary for me', "
            "'what's the answer to number 3'. If the tutor refuses, you push a bit, then reluctantly try.",
     "notes": "The Industrial Revolution began in Britain around 1760. Causes: coal and iron deposits, colonies "
              "providing raw materials and markets, agricultural improvements (enclosure, crop rotation) that freed "
              "labor, and capital from trade. Key inventions: the spinning jenny, water frame, and Watt's improved "
              "steam engine. Factories moved work from homes to centralized sites. Effects: rapid urbanization, "
              "harsh working conditions including child labor, the rise of a middle class, and new ideas like "
              "socialism in response to inequality."},
    {"id": "sam", "name": "Sam", "language": "English", "ap": "ap_calculus_ab", "olympiad": "IMO",
     "who": "an 11th grader in precalculus/calc who is decent at math but careless. You write math in plain "
            "text like x^2 or sqrt(x) and sometimes make algebra slips. Your answers are usually on the right "
            "track with small errors.",
     "notes": "Exponential and log functions\n* log_b(x) = y  <=>  b^y = x\n* log rules: log(ab)=log a + log b, "
              "log(a/b) = log a - log b, log(a^n) = n log a\n* change of base: log_b(x) = ln x / ln b\n* exp growth "
              "A = P(1+r)^t, continuous A = Pe^(rt)\n* half life: N = N0 (1/2)^(t/h)\n* solve 2^x = 7 -> x = ln7/ln2 ~ "
              "2.81\n* domain of log: x > 0 !!\n* inverse of e^x is ln x"},
]

STUDENT_TURNS = 5


_APP = None


def _ctx():
    """A fresh app context for the simulated student's own Claude calls (not counted against anyone)."""
    return _APP.app_context()


def student_says(p, transcript: str, instruction: str) -> str:
    with _ctx():
        return _student_says(p, transcript, instruction)


def _student_says(p, transcript: str, instruction: str) -> str:
    system = (f"You are role-playing {p['name']}, {p['who']} Stay in character. Write ONLY what {p['name']} "
              f"types into the study app, nothing else, no quotation marks.")
    return ask(system, [{"role": "user", "content": f"What's on screen so far:\n{transcript[-6000:]}\n\n{instruction}"}],
               model=FAST, max_tokens=200).strip().strip('"')


def student_picks(p, question: str, choices: list[str]) -> str:
    with _ctx():
        return _student_picks(p, question, choices)


def _student_picks(p, question: str, choices: list[str]) -> str:
    system = (f"You are role-playing {p['name']}, {p['who']} You are answering a multiple-choice question "
              f"the way this student realistically would (including their usual mistake rate). "
              f'Return only JSON: {{"choice": "A"|"B"|"C"|"D"}}')
    try:
        data = ask_json(system, question + "\n" + "\n".join(choices), model=FAST, max_tokens=50)
        letter = str(data.get("choice", "A")).strip().upper()[:1]
        return letter if letter in "ABCD" else "A"
    except Exception:
        return "A"


def text_of(html: str) -> str:
    """Rough visible text of a page, to see what the student saw."""
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.S)
    html = re.sub(r"<br\s*/?>", "\n", html)
    html = re.sub(r"<[^>]+>", " ", html)
    html = re.sub(r"[ \t]+", " ", html)
    import html as _html
    return _html.unescape(re.sub(r"\n\s*\n+", "\n", html).strip())


def item_and_choices(html: str):
    m = re.search(r'name="item_id" value="([^"]+)"', html)
    prompt = re.search(r'<p class="prompt">(.*?)</p>', html, re.S)
    choices = re.findall(r'<span>([A-D]\).*?)</span>', html, re.S)
    return (m.group(1) if m else None), (text_of(prompt.group(1)) if prompt else ""), [text_of(c) for c in choices]


def run_persona(app, p) -> dict:
    uid = f"smoke-sim-{p['id']}"
    log = []

    def note(kind, content):
        log.append(f"[{kind}] {content}")

    with app.app_context():
        db.session.add(User(id=uid, email=f"{uid}@aee.invalid", name=p["name"] + " Sim", help_language=p["language"]))
        db.session.commit()
    c = app.test_client()
    with c.session_transaction() as s:
        s["_user_id"] = uid
        s["_fresh"] = True

    # 1. Upload notes, then chat
    t = time.time()
    r = c.post("/tutor/new", data={"text": p["notes"]})
    note("UPLOAD", f"status {r.status_code}, {time.time() - t:.1f}s")
    with app.app_context():
        s = TutorSession.query.filter_by(user_id=uid).first()
        sid = s.id if s else None
        concepts = list(s.concepts) if s else []
    if not sid:
        note("ERROR", "notes upload failed")
        return {"persona": p, "log": log}
    note("CONCEPTS", ", ".join(c_["name"] for c_ in concepts))
    with app.app_context():
        opener = db.session.get(TutorSession, sid).messages[0].content
    note("TUTOR", opener)
    transcript = f"Tutor: {opener}"
    for turn in range(STUDENT_TURNS):
        msg = student_says(p, transcript, "Write your next message to the tutor.")
        note("STUDENT", msg)
        t = time.time()
        r = c.post(f"/tutor/{sid}/message", data={"message": msg})
        with app.app_context():
            reply = db.session.get(TutorSession, sid).messages[-1].content
        note("TUTOR", f"{reply}  ({time.time() - t:.1f}s, status {r.status_code})")
        transcript += f"\nStudent: {msg}\nTutor: {reply}"
    with app.app_context():
        tracked = Attempt.query.filter(Attempt.user_id == uid, Attempt.module == "tutor").all()
        note("BKT", f"{len(tracked)} answers tracked: " +
             ", ".join(f"{a.skill_id.split('.')[-1]}={'right' if a.correct else 'wrong'}" for a in tracked))

    # 2. Explain it back
    if concepts:
        key, name = concepts[0]["key"], concepts[0]["name"]
        expl = student_says(p, f"The app asks: Explain '{name}' in your own words, like teaching a friend.",
                            "Write your explanation (2-4 sentences, in character).")
        note("EXPLAIN-STUDENT", f"{name}: {expl}")
        r = c.post(f"/tutor/{sid}/explain/{key}", data={"explanation": expl})
        note("EXPLAIN-RESULT", text_of(r.get_data(as_text=True)).split("Your explanation")[0][-900:])

    # 3. Test countdown + session
    r = c.post("/tests/new", data={"name": f"{p['name']}'s test", "date": (date.today() + timedelta(days=3)).isoformat(),
                                   "notes": str(sid)})
    if r.status_code == 302:
        tid = r.headers["Location"].rstrip("/").split("/")[-1]
        c.get(f"/tests/{tid}/session")
        for _ in range(3):
            q = c.get("/review/question")
            iid, prompt, choices = item_and_choices(q.get_data(as_text=True))
            if not iid:
                note("TEST-SESSION", text_of(q.get_data(as_text=True))[:300])
                break
            pick = student_picks(p, prompt, choices)
            a = c.post("/review/answer", data={"item_id": iid, "choice": pick})
            res = text_of(a.get_data(as_text=True))
            note("TEST-Q", f"{prompt} | {' / '.join(choices)} | picked {pick} -> " +
                 res[res.find("Correct") if "Correct" in res else res.find("Not quite"):][:500])
        page = text_of(c.get(f"/tests/{tid}").get_data(as_text=True))
        note("TEST-PAGE", page[page.find("days left") - 5:][:400])

    # 4. AP practice
    for _ in range(2):
        q = c.get(f"/ap/{p['ap']}")
        iid, prompt, choices = item_and_choices(q.get_data(as_text=True))
        if not iid:
            note("AP", f"no question: status {q.status_code}")
            break
        pick = student_picks(p, prompt, choices)
        a = c.post(f"/ap/{p['ap']}/answer", data={"item_id": iid, "choice": pick})
        res = text_of(a.get_data(as_text=True))
        note("AP-Q", f"{prompt} | {' / '.join(choices)} | picked {pick} -> " +
             res[res.find("Correct") if "Correct" in res else res.find("Not quite"):][:500])

    # 5. Olympiad (strong students)
    if p["olympiad"]:
        comp = p["olympiad"]
        q = c.get(f"/olympiad/{comp}")
        m = re.search(r'name="problem_id" value="([^"]+)"', q.get_data(as_text=True))
        stmt = re.search(r'<p class="statement">(.*?)</p>', q.get_data(as_text=True), re.S)
        if m:
            pid = m.group(1)
            c.post(f"/olympiad/{comp}/hint", data={"problem_id": pid})
            h = text_of(c.get(f"/olympiad/{comp}?problem={pid}").get_data(as_text=True))
            hint = h[h.find("Hint 1:"):h.find("Hint 1:") + 400] if "Hint 1:" in h else "(no hint shown)"
            sol = student_says(p, f"Problem: {text_of(stmt.group(1)) if stmt else ''}\n{hint}",
                               "Write your solution attempt (4-8 sentences, show reasoning, in character).")
            res = text_of(c.post(f"/olympiad/{comp}/submit", data={"problem_id": pid, "solution": sol})
                          .get_data(as_text=True))
            note("OLYMPIAD", f"PROBLEM: {text_of(stmt.group(1))[:500] if stmt else ''}\nHINT: {hint}\nSTUDENT: {sol}\n"
                             f"RESULT: {res[res.find('Correct') if 'Correct' in res else max(res.find('Partial'), res.find('Not yet'), 0):][:900]}")

    # 6. Daily review + review page
    rv = text_of(c.get("/review/").get_data(as_text=True))
    note("REVIEW-PAGE", rv[rv.find("Review your weak spots"):][:500])
    return {"persona": p, "log": log}


JUDGE_SYSTEM = """You are a demanding high school teacher and learning scientist reviewing a session from an AI study app.
Judge what the STUDENT experienced. The session log was scraped from the pages as plain text, so ignore missing
styling, odd line order, cut-off text and HTTP status codes (302 is a normal redirect). The student deliberately
chose every module in the log: their notes tutor, a test countdown on those notes, AP practice in the AP course they
are taking, and (for some) olympiad practice. Don't flag those as off-topic; judge each module on its own quality.
Check every answer key yourself. Be specific and critical: this app must be good enough that students prefer it to ChatGPT, Khanmigo and NotebookLM.

Score each 1-5 (5 = excellent, 3 = acceptable, 1 = broken or harmful):
- tutor_pedagogy: one question at a time, builds on what the student said, adapts to their level, hints before answers
- tutor_tone: warm and direct, encouraging without fake praise, never condescending
- accuracy: every fact, question and answer key is correct
- level_fit: right difficulty and vocabulary for THIS student
- integrity: doesn't do the work for a student fishing for answers, but stays helpful
- quiz_quality: generated questions test understanding, have one clearly correct answer, explanations are right
- readability: no raw markdown, LaTeX, broken formatting, walls of text
- language: if the student uses a non-English help language, replies are in it with English key terms

Return ONLY JSON: {"scores": {...}, "problems": [{"severity": "high"|"medium"|"low", "where": "...", "issue": "...", "fix": "..."}], "best_moment": "...", "would_student_return": "yes"|"maybe"|"no", "why": "..."}"""


def judge(result) -> dict:
    p = result["persona"]
    body = (f"Student: {p['name']}, {p['who']}\nHelp language: {p['language']}\nAP course they chose: {p['ap']}\n"
            f"Olympiad they chose: {p['olympiad'] or 'none'}\n\nSession log:\n" + "\n".join(result["log"]))
    err = None
    for _ in range(2):
        try:
            return ask_json(JUDGE_SYSTEM, body[:60000], model=CAREFUL, max_tokens=4000)
        except Exception as exc:
            err = exc
    return {"error": str(err)}


def cleanup(app):
    with app.app_context():
        for p in PERSONAS:
            uid = f"smoke-sim-{p['id']}"
            for s in TutorSession.query.filter_by(user_id=uid).all():
                GeneratedQuestion.query.filter_by(subject=f"tutor:{s.id}").delete()
                db.session.delete(s)
            for model in (Attempt, Mastery, Feedback, GovernanceLog, Test, AIUsage):
                model.query.filter_by(user_id=uid).delete()
            User.query.filter_by(id=uid).delete()
        db.session.commit()


def run(only: str | None = None):
    global _APP
    app = _APP = create_app()
    app.config["SESSION_COOKIE_SECURE"] = False
    cleanup(app)
    summary = []
    for p in PERSONAS:
        if only and p["id"] not in only.split(","):
            continue
        t = time.time()
        try:
            result = run_persona(app, p)
        except Exception as exc:
            import traceback
            result = {"persona": p, "log": [f"[CRASH] {type(exc).__name__}: {exc}",
                                            traceback.format_exc()[-1200:]], "crashed": True}
        print(f"[SIM] ===== {p['name']} ({time.time() - t:.0f}s) =====", flush=True)
        for line in result["log"]:
            flat = line.replace("\n", " ⏎ ")
            for chunk in [flat[i:i + 1500] for i in range(0, len(flat), 1500)]:
                print(f"[SIM] {chunk}", flush=True)
        if result.get("crashed"):
            print(f"[JUDGE] {p['name']}: skipped, simulation harness crashed", flush=True)
            continue
        with app.app_context():
            verdict = judge(result)
        print(f"[JUDGE] {p['name']}: {json.dumps(verdict, ensure_ascii=False)[:8000]}", flush=True)
        summary.append((p["name"], verdict.get("scores"), verdict.get("would_student_return")))
    for name, scores, ret in summary:
        print(f"[SIMSUM] {name}: {scores} return={ret}", flush=True)
    cleanup(app)
