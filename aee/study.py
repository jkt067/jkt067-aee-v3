"""Daily review and Test countdown.

Both run the same kind of session: a short queue of quick questions chosen by
the scheduler in practice.py. The queue lives in the browser session, so a
student can leave and come back to the same set.
"""
from datetime import date, timedelta

from flask import Blueprint, abort, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required

from . import ap, bkt, coach, practice
from .ai import AIUnavailable
from .mastery import get_p_known, record_attempt, seconds_since
from .models import Mastery, Test, TutorSession, db

bp = Blueprint("study", __name__)


# ---------- Tests ----------

def test_skills(t: Test) -> list[str]:
    skills = []
    for sid in t.tutor_session_ids:
        s = db.session.get(TutorSession, sid)
        if s and s.user_id == t.user_id:
            skills += [f"tutor.{s.id}.{c['key']}" for c in s.concepts]
    for subject in t.ap_subjects:
        if subject in ap.subjects():
            skills += [sid for sid, _ in ap.skills_for(subject)]
    return skills


def own_test(test_id: int) -> Test:
    t = db.session.get(Test, test_id)
    if t is None or t.user_id != current_user.id:
        abort(404)
    return t


def upcoming_tests(user_id: str) -> list[dict]:
    tests = (Test.query.filter(Test.user_id == user_id, Test.date >= date.today())
             .order_by(Test.date).all())
    return [{"t": t, "days": (t.date - date.today()).days,
             "ready": practice.readiness(user_id, test_skills(t))} for t in tests]


@bp.route("/tests/new", methods=["GET", "POST"])
@login_required
def new_test():
    notes = TutorSession.query.filter_by(user_id=current_user.id).order_by(TutorSession.created_at.desc()).all()
    if request.method == "GET":
        return render_template("study/new_test.html", notes=notes, catalog=ap.catalog(),
                               today=date.today().isoformat())
    name = (request.form.get("name") or "").strip()[:120]
    try:
        when = date.fromisoformat(request.form.get("date", ""))
    except ValueError:
        when = None
    note_ids = [int(x) for x in request.form.getlist("notes") if x.isdigit()]
    note_ids = [n.id for n in notes if n.id in note_ids]
    subjects = [s for s in request.form.getlist("ap") if s in ap.subjects()]
    error = None
    if not name:
        error = "Give the test a name, like \"Chem unit 4\"."
    elif when is None or when < date.today():
        error = "Pick a date that's today or later."
    elif not note_ids and not subjects:
        error = "Choose at least one set of notes or an AP subject the test covers."
    if error:
        return render_template("study/new_test.html", notes=notes, catalog=ap.catalog(),
                               today=date.today().isoformat(), error=error, form=request.form), 400
    t = Test(user_id=current_user.id, name=name, date=when, tutor_session_ids=note_ids, ap_subjects=subjects)
    db.session.add(t)
    db.session.commit()
    return redirect(url_for("study.test_page", test_id=t.id))


@bp.route("/tests/<int:test_id>")
@login_required
def test_page(test_id):
    t = own_test(test_id)
    skills = test_skills(t)
    tried = {m.skill_id for m in Mastery.query.filter_by(user_id=current_user.id).all() if m.attempts}
    ideas = []
    for sid in skills:
        label = practice.skill_label(sid)
        if label:
            p = get_p_known(current_user.id, sid)
            status = ("Not started" if sid not in tried else "Solid" if p >= bkt.MASTERY_THRESHOLD
                      else "Getting there" if p >= 0.6 else "Needs work")
            ideas.append({"name": label[0], "where": label[1], "p": p, "status": status, "skill_id": sid})
    from . import learner
    path = learner.map_nodes(current_user.id, [(i["skill_id"], i["name"]) for i in ideas])
    ideas.sort(key=lambda i: i["p"])
    days = (t.date - date.today()).days
    ready = practice.readiness(current_user.id, skills)
    counts = {s: sum(1 for i in ideas if i["status"] == s) for s in ("Solid", "Getting there", "Needs work", "Not started")}
    sessions_left = max(days, 0) + 1
    if counts["Not started"] == len(ideas):
        status_line = ("You haven't practiced any of these yet, which is where everyone starts. "
                       "Today's session begins with the ideas that matter most.")
    else:
        parts = [f"{n} {s.lower()}" for s, n in counts.items() if n]
        status_line = ", ".join(parts) + (f". You have {sessions_left} day{'s' if sessions_left != 1 else ''} "
                                         "for a short session each day; that spacing helps it stick better than "
                                         "one long session the night before.")
    return render_template("study/test.html", t=t, ideas=ideas, days=days, ready=ready, path=path,
                           status_line=status_line, sessions_left=sessions_left)


@bp.route("/tests/<int:test_id>/delete", methods=["POST"])
@login_required
def delete_test(test_id):
    db.session.delete(own_test(test_id))
    db.session.commit()
    return redirect(url_for("main.dashboard"))


# ---------- Review sessions (daily or for a test) ----------

def start_queue(kind: str, skills: list[str], back: str):
    session["review"] = {"kind": kind, "queue": skills, "i": 0, "right": 0, "back": back, "item": None}


@bp.route("/review/daily")
@login_required
def daily():
    skills = practice.plan(current_user.id)
    if not skills:
        return render_template("study/empty_daily.html")
    start_queue("Daily review", skills, url_for("main.dashboard"))
    return redirect(url_for("study.question"))


@bp.route("/tests/<int:test_id>/session")
@login_required
def test_session(test_id):
    t = own_test(test_id)
    skills = practice.plan(current_user.id, test_skills(t))
    if not skills:
        abort(404)
    start_queue(t.name, skills, url_for("study.test_page", test_id=t.id))
    return redirect(url_for("study.question"))


@bp.route("/review/question")
@login_required
def question():
    r = session.get("review")
    if not r:
        return redirect(url_for("main.dashboard"))
    if r["i"] >= len(r["queue"]):
        return render_template("study/done.html", r=r)
    skill_id = r["queue"][r["i"]]
    try:
        q = practice.quick_question(current_user.id, skill_id)
    except AIUnavailable:
        r["i"] += 1  # skip an idea we can't make a question for right now
        session["review"] = r
        return redirect(url_for("study.question"))
    r["item"] = q["item_id"]
    session["review"] = r
    return render_template("study/question.html", r=r, q=q, p_known=get_p_known(current_user.id, skill_id))


@bp.route("/review/answer", methods=["POST"])
@login_required
def answer():
    r = session.get("review")
    item_id = request.form.get("item_id", "")
    choice = request.form.get("choice", "").strip().upper()[:1]
    if not r or item_id != r.get("item") or r["i"] >= len(r["queue"]):
        return redirect(url_for("study.question"))  # stale or double submit
    g = practice.grade(item_id, choice)
    if g is None:
        abort(400)
    skill_id = r["queue"][r["i"]]
    before = get_p_known(current_user.id, skill_id)
    row = record_attempt(current_user.id, "review", skill_id, item_id, g["correct"], choice=choice,
                         seconds=seconds_since(request.form.get("shown_at")))
    r["i"] += 1
    r["right"] += int(g["correct"])
    r["item"] = None
    session["review"] = r
    label = practice.skill_label(skill_id)
    stuck = not g["correct"] and coach.is_stuck(current_user.id, skill_id)
    return render_template("study/result.html", r=r, q=g, choice=choice, before=before, after=row.p_known,
                           skill_name=label[0] if label else "", where=label[1] if label else "",
                           stuck=stuck, skill_id=skill_id,
                           missed=coach.missed_questions(current_user.id, skill_id) if stuck else [],
                           step=coach.step_back(current_user.id, skill_id) if stuck else None,
                           similar=(not g["correct"] and not stuck and r.get("again", 0) < 3
                                    and practice.has_fresh(current_user.id, skill_id)))


@bp.route("/review/again", methods=["POST"])
@login_required
def again():
    """After a miss: put the same idea next in the queue for an immediate second try."""
    r = session.get("review")
    if r and 0 < r["i"] <= len(r["queue"]) and r.get("again", 0) < 3:
        r["queue"].insert(r["i"], r["queue"][r["i"] - 1])
        r["again"] = r.get("again", 0) + 1
        session["review"] = r
    return redirect(url_for("study.question"))


@bp.route("/tests/<int:test_id>/sheet")
@login_required
def sheet(test_id):
    """A one-page study sheet built around what this student keeps missing. No AI: saved questions only."""
    from . import learner
    t = own_test(test_id)
    ideas = []
    for sid in test_skills(t):
        label = practice.skill_label(sid)
        if not label:
            continue
        p = get_p_known(current_user.id, sid)
        m = learner.idea_material(current_user.id, sid)
        ideas.append({"name": label[0], "where": label[1], "p": p, "status": learner.status_of(p),
                      "missed": m["missed"][:3], "key": m["other"][:1] if not m["missed"] else []})
    order = {"Needs work": 0, "Getting there": 1, "Solid": 2}
    focus = sorted([i for i in ideas if i["status"] != "Solid"], key=lambda i: (order[i["status"]], i["p"]))
    return render_template("study/sheet.html", t=t, ideas=ideas, focus=focus[:3],
                           days=(t.date - date.today()).days)


@bp.route("/cards")
@login_required
def cards():
    """Flashcards from your own checked questions: the ones you missed first, then your weakest ideas."""
    from . import learner
    test_id = request.args.get("test", type=int)
    skills = test_skills(own_test(test_id)) if test_id else [
        m.skill_id for m in Mastery.query.filter_by(user_id=current_user.id).order_by(Mastery.p_known).limit(15).all()]
    deck, seen = [], set()
    for sid in skills:
        label = practice.skill_label(sid)
        if not label:
            continue
        m = learner.idea_material(current_user.id, sid)
        for q in m["missed"] + m["other"][:3]:
            if q["item_id"] in seen:
                continue
            seen.add(q["item_id"])
            deck.append({"idea": label[0], "q": q["prompt"], "a": q["answer"], "why": q.get("explanation") or "",
                         "trap": q.get("trap") or "", "missed": bool(q.get("picked"))})
    deck.sort(key=lambda c: not c["missed"])
    return render_template("study/cards.html", deck=deck[:40], test_id=test_id)
