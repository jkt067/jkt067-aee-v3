"""AP practice.

How the next question is chosen:
1. Each subject is split into skills (units for hand-written questions,
   skill areas for AI-written ones).
2. Pick the skill with the lowest BKT estimate that isn't mastered yet, so
   practice goes where the student is weakest.
3. Within that skill, pick a question the student hasn't seen recently.

Five subjects have hand-written questions (data/ap_problems.json). The other
33 get multiple-choice questions written by Claude, which are checked for the
right shape and saved so they can be reused and reviewed.
"""
import json
import re
import random
from functools import lru_cache
from pathlib import Path

from flask import Blueprint, abort, render_template, request
from flask_login import current_user, login_required

from . import bkt, coach, difficulty, questions
from .governance import review
from .ai import CAREFUL, AIUnavailable, ask_json
from .mastery import get_p_known, record_attempt, recently_seen_items, seconds_since
from .models import GeneratedQuestion, db

bp = Blueprint("ap", __name__, url_prefix="/ap")
DATA = Path(__file__).parent / "data"
LETTERS = ("A", "B", "C", "D")


@lru_cache
def catalog() -> dict:
    return json.loads((DATA / "ap_catalog.json").read_text())


@lru_cache
def subjects() -> dict:
    return {s["id"]: {**s, "category": cat} for cat, items in catalog().items() for s in items}


@lru_cache
def bank() -> dict:
    """Hand-written multiple-choice questions, grouped by subject. Each gets a skill_id."""
    raw = json.loads((DATA / "ap_problems.json").read_text())
    out = {}
    for subject, problems in raw.items():
        mc = []
        for p in problems:
            if p.get("question_type") != "multiple_choice":
                continue  # free-response needs AI grading; coming later
            mc.append({**p, "skill_id": f"{subject}.unit{p['unit_number']}", "skill_name": p["unit"]})
        out[subject] = mc
    # The BC exam covers every AB unit too, so BC students practice those as well (as BC skills).
    if "ap_calculus_ab" in out and "ap_calculus_bc" in out:
        # Own ids, so an answer is credited to the BC course, not AB (the replay caught this).
        out["ap_calculus_bc"] = [{**p, "id": f"bc-{p['id']}", "subject": "ap_calculus_bc",
                                  "skill_id": f"ap_calculus_bc.unit{p['unit_number']}"}
                                 for p in out["ap_calculus_ab"]] + out["ap_calculus_bc"]
    return out


@lru_cache
def written_difficulty() -> dict:
    return {p["id"]: p.get("difficulty") for items in bank().values() for p in items}


def skills_for(subject_id: str) -> list[tuple[str, str]]:
    """(skill_id, readable name) for every skill in a subject."""
    if bank().get(subject_id):
        seen = {}
        for p in bank()[subject_id]:
            seen.setdefault(p["skill_id"], p["skill_name"])

        def unit_number(sid):  # course order (unit 6 before unit 9), not file order
            m = re.search(r"unit(\d+)$", sid)
            return int(m.group(1)) if m else 999
        return sorted(seen.items(), key=lambda kv: unit_number(kv[0]))
    return [(f"{subject_id}.{d}", d.replace("_", " ").capitalize())
            for d in subjects()[subject_id]["skill_domains"]]


def pick_skill(user_id: str, subject_id: str, prefer: str | None = None,
               avoid: frozenset = frozenset()) -> tuple[str, str]:
    """The weakest skill that isn't mastered yet (or the weakest overall if all are)."""
    if prefer in avoid:
        prefer = None
    for sid, name in skills_for(subject_id):
        if sid == prefer:
            return sid, name
    scored = [(get_p_known(user_id, sid), random.random(), sid, name) for sid, name in skills_for(subject_id)]
    open_skills = [s for s in scored if not bkt.is_mastered(s[0])] or scored
    # Teaching studies: gains on one unit flatten after ~4 questions, and after 3 misses more drilling
    # works only about half the time. So rotate away from a unit after a burst, and away from units the student is stuck on.
    last, run = coach.same_skill_streak(user_id, "ap", f"{subject_id}.")
    from . import pace
    rested = [s for s in open_skills if not (s[2] == last and run >= pace.burst(user_id, coach.BURST))
              and s[2] not in avoid and not coach.is_stuck(user_id, s[2])]
    _, _, sid, name = min(rested or open_skills)
    return sid, name


def has_fresh(user_id: str, subject_id: str, skill_id: str) -> bool:
    """A saved (hand-written or checked) question on this unit the student hasn't seen recently."""
    recent = set(recently_seen_items(user_id, "ap")) | set(recently_seen_items(user_id, "review", limit=100))
    if any(p["id"] not in recent for p in bank().get(subject_id, []) if p["skill_id"] == skill_id):
        return True
    saved = GeneratedQuestion.query.filter_by(subject=subject_id, skill_id=skill_id, verified=True).all()
    return any(f"gen{q.id}" not in recent for q in saved)


def next_question(user_id: str, subject_id: str, prefer_skill: str | None = None,
                  avoid: frozenset = frozenset()) -> dict:
    skill_id, skill_name = pick_skill(user_id, subject_id, prefer_skill, avoid)
    recent = set(recently_seen_items(user_id, "ap"))

    last = recently_seen_items(user_id, "ap", limit=1)
    pool = [p for p in bank().get(subject_id, []) if p["skill_id"] == skill_id]
    fresh_bank = [p for p in pool if p["id"] not in recent]
    if fresh_bank:
        p = difficulty.pick(fresh_bank, lambda o: o["id"], user_id, skill_id)
        return {"item_id": p["id"], "skill_id": skill_id, "skill_name": skill_name,
                "prompt": p["prompt"], "choices": p["choices"], "challenge": difficulty.is_challenge(p["id"])}

    # Hand-written questions for this unit are used up (or there are none): use checked AI questions.
    saved = GeneratedQuestion.query.filter_by(subject=subject_id, skill_id=skill_id, verified=True).all()
    fresh = [q for q in saved if f"gen{q.id}" not in recent]
    try:
        q = (difficulty.pick(fresh, lambda o: f"gen{o.id}", user_id, skill_id) if fresh
             else generate_question(subject_id, skill_id, skill_name))
    except AIUnavailable:
        # Couldn't write a new question right now (AI off or out of budget). Never re-serve the one just
        # answered. Stay on this unit first: reuse its questions, hand-written or checked AI, the one seen
        # longest ago first. Only if the unit has nothing else, move to another unit (the student is told why).
        # (The live replay found the old order jumping to any saved AI question in the subject first,
        # which sent students to another unit 721 times while their own unit still had questions.)
        seen_order = {item: i for i, item in enumerate(recently_seen_items(user_id, "ap", limit=200))}
        age = lambda item: seen_order.get(item, 10**6)  # noqa: E731  bigger = seen longer ago (or never)
        names = dict(skills_for(subject_id))
        same_unit = [(p["id"], p) for p in pool if p["id"] not in last] + \
                    [(f"gen{q.id}", q) for q in saved if f"gen{q.id}" not in last]
        if same_unit:
            item, p = max(same_unit, key=lambda c: (age(c[0]), random.random()))
            return {"item_id": item, "skill_id": skill_id, "skill_name": skill_name,
                    "prompt": p["prompt"] if isinstance(p, dict) else p.prompt,
                    "choices": p["choices"] if isinstance(p, dict) else p.choices, "seen_before": item in recent}
        others = [(p["id"], p["skill_id"], p) for p in bank().get(subject_id, [])
                  if p["skill_id"] != skill_id and p["id"] not in last and p["skill_id"] not in avoid] + \
                 [(f"gen{q.id}", q.skill_id, q) for q in GeneratedQuestion.query.filter_by(subject=subject_id, verified=True).all()
                  if q.skill_id != skill_id and f"gen{q.id}" not in last and q.skill_id not in avoid]
        if others:
            item, sid, p = max(others, key=lambda c: (age(c[0]), -get_p_known(user_id, c[1])))
            return {"item_id": item, "skill_id": sid, "skill_name": names.get(sid, ""),
                    "prompt": p["prompt"] if isinstance(p, dict) else p.prompt,
                    "choices": p["choices"] if isinstance(p, dict) else p.choices,
                    "seen_before": item in recent, "switched_from": skill_name}
        if not pool:
            raise
        p = pool[0]
        return {"item_id": p["id"], "skill_id": skill_id, "skill_name": skill_name,
                "prompt": p["prompt"], "choices": p["choices"], "seen_before": True}
    return {"item_id": f"gen{q.id}", "skill_id": skill_id, "skill_name": skill_name,
            "prompt": q.prompt, "choices": q.choices, "challenge": difficulty.is_challenge(f"gen{q.id}")}


GENERATOR_SYSTEM = (
    "You write accurate AP-level multiple-choice practice questions in the style of the real AP exam. "
    "Test understanding and reasoning, not trivia."
)


def generate_question(subject_id: str, skill_id: str, skill_name: str) -> GeneratedQuestion:
    subject = subjects()[subject_id]
    question = questions.write(GENERATOR_SYSTEM,
                               f"Subject: {subject['name']} ({subject['description']})\n"
                               f"Skill: {skill_name}\nStyle: {subject.get('tutor_style', '')}\n"
                               "Write one medium-difficulty question.", where="ap_generated",
                               model=CAREFUL)
    q = GeneratedQuestion(subject=subject_id, skill_id=skill_id, **question)
    db.session.add(q)
    db.session.commit()
    return q


def validate_generated(data: dict) -> dict:
    """Reject anything that isn't a clean 4-choice question with one valid answer."""
    choices = data.get("choices")
    answer = str(data.get("correct_answer", "")).strip().upper()[:1]
    ok = (isinstance(data.get("prompt"), str) and len(data["prompt"]) >= 20
          and isinstance(choices, list) and len(choices) == 4
          and all(isinstance(c, str) and c.startswith(f"{L})") for c, L in zip(choices, LETTERS))
          and answer in LETTERS)
    if not ok:
        raise AIUnavailable("The AI wrote a question in the wrong format")
    return {"prompt": data["prompt"].strip(), "choices": choices,
            "correct_answer": answer,
            "explanation": review((data.get("explanation") or "").strip(), where="ap_generated")}


def lookup(item_id: str) -> dict | None:
    """Find a question by id, wherever it came from, including its answer."""
    if item_id.startswith("gen") and item_id[3:].isdigit():
        q = db.session.get(GeneratedQuestion, int(item_id[3:]))
        if q:
            return {"skill_id": q.skill_id, "prompt": q.prompt, "choices": q.choices,
                    "correct_answer": q.correct_answer, "explanation": q.explanation,
                    "why_wrong": q.why_wrong or {}}
        return None
    for problems in bank().values():
        for p in problems:
            if p["id"] == item_id:
                return p
    return None


@bp.route("/")
@login_required
def subjects_page():
    return render_template("ap/subjects.html", catalog=catalog(), has_bank=set(k for k, v in bank().items() if v))


@bp.route("/<subject_id>")
@login_required
def practice(subject_id):
    if subject_id not in subjects():
        abort(404)
    try:
        q = next_question(current_user.id, subject_id, request.args.get("skill"), coach.snoozed())
    except AIUnavailable:
        return render_template("message.html", title="Couldn't load a question",
                               text="The question writer is having trouble right now. Please try again in a minute."), 503
    return render_template("ap/question.html", subject=subjects()[subject_id], q=q,
                           p_known=get_p_known(current_user.id, q["skill_id"]))


@bp.route("/<subject_id>/answer", methods=["POST"])
@login_required
def answer(subject_id):
    if subject_id not in subjects():
        abort(404)
    item_id = request.form.get("item_id", "")
    choice = request.form.get("choice", "").strip().upper()[:1]
    q = lookup(item_id)
    if q is None or choice not in LETTERS:
        abort(400)
    before = get_p_known(current_user.id, q["skill_id"])
    correct = choice == q["correct_answer"]
    row = record_attempt(current_user.id, "ap", q["skill_id"], item_id, correct, choice=choice,
                         seconds=seconds_since(request.form.get("shown_at")))
    stuck = not correct and coach.is_stuck(current_user.id, q["skill_id"])
    return render_template("ap/result.html", subject=subjects()[subject_id], q=q, choice=choice,
                           correct=correct, before=before, after=row.p_known,
                           mastered=bkt.is_mastered(row.p_known),
                           stuck=stuck, skill_id=q["skill_id"],
                           skill_name=dict(skills_for(subject_id)).get(q["skill_id"], ""),
                           missed=coach.missed_questions(current_user.id, q["skill_id"]) if stuck else [],
                           step=coach.step_back(current_user.id, q["skill_id"]) if stuck else None,
                           similar=(not correct and not stuck
                                    and has_fresh(current_user.id, subject_id, q["skill_id"])))
