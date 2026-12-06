"""Replay real students' answer records through AEE, as if they were AEE users.

Each record (aee/data/replay_students.json, from ASSISTments 2009/2015 and KDD Cup
2010 test students) is a real student's right/wrong answers in order. Their skills
are mapped onto an AP subject's units, keeping the order they first met them. For
every real answer, the simulated user opens that unit in AEE, picks the right or a
wrong choice to match what the real student did, and the harness records what AEE
does: the grade, the estimate before and after, the stuck card, repeated questions,
response times, and HTTP errors. After each student it opens every page a real user
would visit (dashboard, review, mistakes, How you learn, idea evidence, test page,
study sheet, flashcards).

Because the real student's later answers are known, the replay can check AEE's
claims: when AEE says "Solid", does the real student keep getting it right? When
the stuck card fires, were they really struggling?

AI is switched off for the replay (no credits): only hand-written and saved
questions are served, exactly what a student sees when no new question can be written.

Run locally:   python -m aee.replay            (in-memory database)
On Railway:    RUN_REPLAY=1 on the test service (real database, users named smoke-replay-*)
"""
import json
import random
import re
import time
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

from . import ap, bkt
from .models import (AIUsage, Attempt, Feedback, GovernanceLog, Mastery, Test, User, db)

DATA = Path(__file__).parent / "data" / "replay_students.json"
# Every subject with a hand-written bank, so real student histories exercise all of them.
SUBJECTS = ["ap_chemistry", "ap_calculus_ab", "ap_physics_c_mech", "ap_physics_c_em", "ap_calculus_bc", "ap_statistics",
            "ap_physics_1", "ap_economics_macro", "ap_economics_micro", "ap_biology", "ap_environmental_science",
            "ap_psychology", "ap_us_government", "ap_us_history", "ap_world_history", "ap_human_geography",
            "ap_computer_science_a", "ap_english_language", "ap_english_literature"]
PAGES = ["/dashboard", "/review/", "/review/mistakes", "/review/me", "/cards"]


def auc(pred, y):
    pos = sorted(p for p, r in zip(pred, y) if r)
    neg = sorted(p for p, r in zip(pred, y) if not r)
    if not pos or not neg:
        return None
    import bisect
    wins = 0.0
    for p in pos:
        lo = bisect.bisect_left(neg, p)
        hi = bisect.bisect_right(neg, p)
        wins += lo + 0.5 * (hi - lo)
    return wins / (len(pos) * len(neg))


def first_streak(v, n=3):
    c = 0
    for i, r in enumerate(v):
        c = c + 1 if r else 0
        if c >= n:
            return i
    return None


def map_skills(answers, subject):
    """Real skills -> AP units, in the order the student first met them; extra skills are dropped."""
    units = [u for u, _ in ap.skills_for(subject)]
    mapping = {}
    for s, _ in answers:
        if s not in mapping and len(mapping) < len(units):
            mapping[s] = units[len(mapping)]
    return mapping


def run_student(app, rec, idx, log, prefix):
    uid = f"{prefix}{idx}"
    subject = SUBJECTS[idx % len(SUBJECTS)]
    with app.app_context():
        mapping = map_skills(rec["answers"], subject)
        db.session.add(User(id=uid, email=f"{uid}@aee.invalid", name=f"Replay {idx}"))
        db.session.commit()
    c = app.test_client()
    with c.session_transaction() as s:
        s["_user_id"] = uid
        s["_fresh"] = True
    rnd = random.Random(idx)
    last_item = {}
    prev_item = None
    for n, (skill, right) in enumerate(rec["answers"]):
        unit = mapping.get(skill)
        if unit is None:
            continue
        t = time.time()
        r = c.get(f"/ap/{subject}?skill={unit}")
        get_ms = (time.time() - t) * 1000
        html = r.get_data(as_text=True)
        m = re.search(r'name="item_id" value="([^"]+)"', html)
        if r.status_code != 200 or not m:
            log["errors"].append(f"GET /ap/{subject}?skill={unit} -> {r.status_code}: {re.sub('<[^>]+>', ' ', html)[:160]}")
            continue
        item = m.group(1)
        with app.app_context():  # AI-written questions live in the database
            q = ap.lookup(item)
        served = q["skill_id"]
        log["served_other"] += served != unit
        log["repeat_same"] += last_item.get(served) == item
        log["repeat_consecutive"] += prev_item == item
        last_item[served] = item
        prev_item = item
        log["challenge"] += "Challenge question" in html
        choice = q["correct_answer"] if right else rnd.choice([L for L in "ABCD" if L != q["correct_answer"]])
        with app.app_context():
            before = db.session.get(Mastery, (uid, served))
            p_before = before.p_known if before else None
        t = time.time()
        a = c.post(f"/ap/{subject}/answer", data={"item_id": item, "choice": choice,
                                                   "shown_at": str(int(time.time()) - rnd.randint(8, 90))})
        post_ms = (time.time() - t) * 1000
        res = a.get_data(as_text=True)
        if a.status_code != 200:
            log["errors"].append(f"POST answer -> {a.status_code}: {re.sub('<[^>]+>', ' ', res)[:160]}")
            continue
        said_correct = "Correct</p>" in res
        if said_correct != bool(right):
            log["grade_mismatch"].append(f"{uid} {item}: real {'right' if right else 'wrong'}, app said "
                                         f"{'Correct' if said_correct else 'Not quite'}")
        stuck = "clicking yet" in res
        with app.app_context():
            att = (Attempt.query.filter_by(user_id=uid).order_by(Attempt.id.desc()).first())
        log["rows"].append({"u": uid, "src": rec["source"], "unit": served, "right": int(right),
                            "pred": att.predicted, "p_before": att.p_before, "stuck": stuck,
                            "similar": "Try a similar one now" in res, "ms": max(get_ms, post_ms)})
        log["ms"].append(get_ms)
        log["ms"].append(post_ms)
        if stuck:  # a real student kept practicing, so they read the solutions and keep going
            c.post("/review/switch", data={"skill_id": served, "action": "keep", "next": f"/ap/{subject}"})

    # Every page a real user would open, with their full history
    with app.app_context():
        db.session.add(Test(user_id=uid, name="Replay test", date=date.today() + timedelta(days=3),
                            tutor_session_ids=[], ap_subjects=[subject]))
        db.session.commit()
        tid = Test.query.filter_by(user_id=uid).first().id
    pages = PAGES + [f"/tests/{tid}", f"/tests/{tid}/sheet", f"/cards?test={tid}"] + \
        [f"/review/idea?skill={u}" for u in list(mapping.values())[:3]]
    for p in pages:
        t = time.time()
        r = c.get(p)
        ms = (time.time() - t) * 1000
        log["page_ms"][p.split("?")[0].rstrip("0123456789/") or p].append(ms)
        if r.status_code != 200:
            log["errors"].append(f"GET {p} -> {r.status_code}: {re.sub('<[^>]+>', ' ', r.get_data(as_text=True))[:160]}")
        elif "Traceback" in r.get_data(as_text=True):
            log["errors"].append(f"GET {p} shows a traceback")


def analyse(log):
    rows = log["rows"]
    out = {"answers replayed": len(rows), "students": len({r["u"] for r in rows}),
           "http errors": len(log["errors"]), "grade mismatches": len(log["grade_mismatch"]),
           "served a different unit than asked": log["served_other"],
           "same question as last time on that unit": log["repeat_same"],
           "exact same question as the one just answered": log["repeat_consecutive"],
           "challenge labels shown": log["challenge"]}
    pred = [r["pred"] for r in rows if r["pred"] is not None]
    y = [r["right"] for r in rows if r["pred"] is not None]
    out["AEE prediction AUC on real answers"] = round(auc(pred, y), 4) if pred else None
    # Calibration
    cal = []
    for lo, hi in ((0, .5), (.5, .7), (.7, .85), (.85, 1.01)):
        sel = [(p, r) for p, r in zip(pred, y) if lo <= p < hi]
        if len(sel) >= 20:
            cal.append(f"said {lo:.0%}-{min(hi, 1):.0%}: n={len(sel)}, predicted {sum(p for p, _ in sel) / len(sel):.0%}, "
                       f"actually right {sum(r for _, r in sel) / len(sel):.0%}")
    out["calibration"] = cal
    # "Solid" claims: the answer right after AEE already considered the unit solid
    solid = [r["right"] for r in rows if r["p_before"] is not None and r["p_before"] >= bkt.MASTERY_THRESHOLD]
    out["answers given while AEE said Solid"] = len(solid)
    out["right when AEE said Solid"] = round(sum(solid) / len(solid), 3) if solid else None
    # Stuck card: was the student really struggling? Compare eventual mastery after the card vs base rate
    by_ru = defaultdict(list)
    for r in rows:
        by_ru[(r["u"], r["unit"])].append(r)
    stuck_runs = [v for v in by_ru.values() if any(x["stuck"] for x in v)]
    other = [v for v in by_ru.values() if not any(x["stuck"] for x in v) and len(v) >= 3]
    out["units where the stuck card fired"] = len(stuck_runs)
    out["stuck runs: reached 3-in-a-row at any point"] = round(
        sum(first_streak([x["right"] for x in v]) is not None for v in stuck_runs) / len(stuck_runs), 3) if stuck_runs else None
    out["other runs (3+ answers): reached 3-in-a-row"] = round(
        sum(first_streak([x["right"] for x in v]) is not None for v in other) / len(other), 3) if other else None
    out["stuck card fired right after a correct answer"] = sum(
        1 for v in stuck_runs for i, x in enumerate(v) if x["stuck"] and i > 0 and v[i - 1]["right"])
    out["stuck cards total"] = sum(x["stuck"] for v in stuck_runs for x in v)
    ms = sorted(log["ms"])
    out["answer/question response time ms (median, 95th, max)"] = [round(ms[len(ms) // 2]), round(ms[int(len(ms) * .95)]),
                                                                    round(ms[-1])] if ms else None
    out["page time ms (median, max)"] = {k: [round(sorted(v)[len(v) // 2]), round(max(v))] for k, v in log["page_ms"].items()}
    return out


def cleanup(app, prefix):
    from .models import TutorSession
    with app.app_context():
        users = [u.id for u in User.query.filter(User.id.like(f"{prefix}%")).all()]
        for uid in users:
            for model in (Attempt, Mastery, Feedback, GovernanceLog, Test, AIUsage):
                model.query.filter_by(user_id=uid).delete()
            TutorSession.query.filter_by(user_id=uid).delete()
            User.query.filter_by(id=uid).delete()
        db.session.commit()


def run(app=None, limit=None, prefix="smoke-replay-", pace_on=True, print_rows=False, refit_after=None,
        do_refit=True):
    from . import create_app
    if app is None:
        app = create_app()
    app.config["SESSION_COOKIE_SECURE"] = False
    app.config["ANTHROPIC_API_KEY"] = None  # no credits: saved questions only
    if not pace_on:
        from . import pace
        pace.pace = lambda user_id: None
    records = json.loads(DATA.read_text())[:limit]
    cleanup(app, prefix)
    log = {"split_at": None, "rows": [], "errors": [], "grade_mismatch": [], "served_other": 0, "repeat_same": 0,
           "repeat_consecutive": 0, "challenge": 0,
           "ms": [], "page_ms": defaultdict(list)}
    t0 = time.time()
    for i, rec in enumerate(records):
        if refit_after is not None and i == refit_after:
            # What the weekly job does on the live site: learn numbers from the students so far.
            from . import difficulty, fit
            with app.app_context():
                learned = fit.refit() if do_refit else []
            difficulty._cache.clear()
            log["refit"] = [(r["skill"], r["answers"], r["students"], r["params"],
                             r["log loss default"], r["fitted"]) for r in learned]
            log["split_at"] = len(log["rows"])
        try:
            run_student(app, rec, i, log, prefix)
        except Exception as exc:  # a crash in the app or harness is itself a finding
            import traceback
            log["errors"].append(f"student {i} crashed: {type(exc).__name__}: {exc}\n{traceback.format_exc()[-2500:]}")
    result = analyse(log)
    from . import pace as _pace
    with app.app_context():
        paces = [_pace.pace(u) for u in sorted({r["u"] for r in log["rows"]})]
    known = [p for p in paces if p is not None]
    result["students with a personal pace"] = f"{len(known)} of {len(paces)}"
    result["their pace values (1.0 = typical)"] = sorted(round(p, 2) for p in known)
    if log.get("split_at") is not None:
        later = dict(log, rows=log["rows"][log["split_at"]:])
        later_result = analyse(later)
        result["learned numbers for"] = log["refit"]
        result["LATER STUDENTS ONLY"] = {k: later_result[k] for k in (
            "answers replayed", "AEE prediction AUC on real answers", "calibration",
            "answers given while AEE said Solid", "right when AEE said Solid", "challenge labels shown")}
    result["seconds"] = round(time.time() - t0)
    print("[REPLAY] " + json.dumps(result, indent=1), flush=True)
    for e in log["errors"][:25]:
        print("[REPLAY-ERROR] " + e, flush=True)
    for e in log["grade_mismatch"][:10]:
        print("[REPLAY-MISMATCH] " + e, flush=True)
    cleanup(app, prefix)
    return result, log


if __name__ == "__main__":
    import sys
    from . import create_app
    from .config import TestConfig

    class Local(TestConfig):
        TESTING = False
        SQLALCHEMY_DATABASE_URI = "sqlite:////tmp/replay.db"
    if Path("/tmp/replay.db").exists():
        Path("/tmp/replay.db").unlink()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(limit=int(args[0]) if args else None, pace_on="--no-pace" not in sys.argv)
    if "--learn" in sys.argv:   # not test accounts, so the app is allowed to learn from them
        opts.update(prefix="replay-", refit_after=30)
    if "--learn-baseline" in sys.argv:
        opts.update(prefix="replay-", refit_after=30, do_refit=False)
    run(create_app(Local), **opts)
