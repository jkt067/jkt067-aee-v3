"""Olympiad prep.

Problems: about 1,500 practice problems in the style of six olympiads, each
with a solution sketch. They were AI-generated, and the page says so.

How it adapts:
1. Pick the student's weakest topic (lowest BKT estimate) in the chosen olympiad.
2. Pick a difficulty that matches their estimate for that topic: a low estimate
   gets the easiest problems in the bank, a high one gets the hardest.
3. Pick a problem in that range they haven't seen recently.

Grading: the student writes their solution in words. Claude (the careful model)
compares it with the solution sketch and returns correct / partial / incorrect,
plus where the reasoning first went wrong.

Hints: three levels, from a nudge to a partial setup. Written once per problem
and saved. If a student uses any hint and then solves it, BKT isn't updated:
a hinted solve doesn't show they could do it alone, and it shouldn't count
against them either.
"""
import json
import random
from functools import lru_cache
from pathlib import Path

from flask import Blueprint, abort, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required

from . import bkt
from .governance import review
from .account import language_instruction
from .ai import CAREFUL, FAST, AIUnavailable, ask_json
from .mastery import get_p_known, record_attempt, recently_seen_items, seconds_since
from .models import Attempt, OlympiadHints, db

bp = Blueprint("olympiad", __name__, url_prefix="/olympiad")

COMPETITIONS = {
    "IMO": "Math (IMO-style)",
    "IPhO": "Physics (IPhO-style)",
    "IChO": "Chemistry (IChO-style)",
    "IOI": "Computing (IOI-style)",
    "IBO": "Biology (IBO-style)",
    "IAO": "Astronomy (IOAA-style)",
}
MAX_SOLUTION_CHARS = 6000


@lru_cache
def bank() -> dict:
    return json.loads((Path(__file__).parent / "data" / "olympiad_problems.json").read_text())


@lru_cache
def by_id() -> dict:
    return {p["id"]: {**p, "competition": comp} for comp, probs in bank().items() for p in probs}


def slug(text: str) -> str:
    return "".join(ch if ch.isalnum() else "_" for ch in text.lower()).strip("_")


def skill_id(comp: str, topic: str) -> str:
    return f"oly.{comp}.{slug(topic)}"


def topics(comp: str) -> list[str]:
    counts = {}
    for p in bank()[comp]:
        counts[p["topic"]] = counts.get(p["topic"], 0) + 1
    return [t for t, n in counts.items() if n >= 3]  # skip one-off topics


def pick_topic(user_id: str, comp: str, prefer: str | None = None) -> str:
    if prefer in topics(comp):
        return prefer
    scored = [(get_p_known(user_id, skill_id(comp, t)), random.random(), t) for t in topics(comp)]
    open_topics = [s for s in scored if not bkt.is_mastered(s[0])] or scored
    return min(open_topics)[2]


def target_difficulty(p_known: float, lo: int, hi: int) -> int:
    """Map an estimate between 0 and 1 onto the bank's difficulty range."""
    return round(lo + p_known * (hi - lo))


def next_problem(user_id: str, comp: str, prefer_topic: str | None = None) -> dict:
    topic = pick_topic(user_id, comp, prefer_topic)
    pool = [p for p in bank()[comp] if p["topic"] == topic]
    lo, hi = min(p["difficulty"] for p in pool), max(p["difficulty"] for p in pool)
    target = target_difficulty(get_p_known(user_id, skill_id(comp, topic)), lo, hi)
    recent = set(recently_seen_items(user_id, "olympiad", limit=200))
    for spread in (0, 1, 2, 10):
        near = [p for p in pool if abs(p["difficulty"] - target) <= spread and p["id"] not in recent]
        if near:
            return random.choice(near)
    return random.choice(pool)


HINT_SYSTEM = (
    "You are a Socratic olympiad coach. Write exactly three escalating hints for the problem. "
    "Hint 1: one question that points at the key idea, no equations. "
    "Hint 2: name the principle or technique and describe only the first step. "
    "Hint 3: set up the approach further, leaving the student to finish. "
    "Never give the final answer or substitute numbers to get a result. "
    'Return only JSON: {"hints": ["...", "...", "..."]}'
)


def get_hints(problem: dict) -> list[str]:
    saved = db.session.get(OlympiadHints, problem["id"])
    if saved:
        return saved.hints
    data = ask_json(HINT_SYSTEM, f"Problem:\n{problem['statement']}\n\nSolution sketch (do not reveal):\n"
                                 f"{problem['solution_sketch']}", model=FAST, max_tokens=700)
    hints = [str(h).strip() for h in data.get("hints", []) if str(h).strip()][:3]
    if len(hints) < 3:
        raise AIUnavailable("Hints came back incomplete")
    db.session.add(OlympiadHints(problem_id=problem["id"], hints=hints))
    db.session.commit()
    return hints


GRADE_SYSTEM = (
    "You grade a student's olympiad solution against a reference solution sketch. "
    "Judge the reasoning, not the wording. A different valid method is fine. "
    "correct = right answer with essentially sound reasoning; partial = real progress or the "
    "right answer with a significant gap; incorrect = wrong approach or answer. "
    'Return only JSON: {"verdict": "correct"|"partial"|"incorrect", '
    '"feedback": 2-4 sentences addressed to the student, specific to what they wrote, '
    '"first_gap": the first place the reasoning breaks or is missing, or "" if none}'
)


def grade(problem: dict, solution: str, user=None) -> dict:
    data = ask_json(GRADE_SYSTEM + language_instruction(user),
                    f"Problem:\n{problem['statement']}\n\nReference sketch:\n{problem['solution_sketch']}"
                    f"\n\nStudent's solution:\n{solution}", model=CAREFUL, max_tokens=800)
    verdict = str(data.get("verdict", "")).lower()
    if verdict not in ("correct", "partial", "incorrect"):
        raise AIUnavailable("Grader returned an unknown verdict")
    return {"verdict": verdict, "feedback": review(str(data.get("feedback", "")), where="olympiad"),
            "first_gap": review(str(data.get("first_gap", "")), where="olympiad")}


def hints_used(problem_id: str) -> int:
    return session.get("oly_hints", {}).get(problem_id, 0)


@bp.route("/")
@login_required
def index():
    return render_template("olympiad/index.html", competitions=COMPETITIONS,
                           counts={c: len(bank()[c]) for c in COMPETITIONS})


@bp.route("/<comp>")
@login_required
def practice(comp):
    if comp not in COMPETITIONS:
        abort(404)
    if request.args.get("problem") in by_id():
        p = by_id()[request.args["problem"]]
    else:
        p = next_problem(current_user.id, comp, request.args.get("topic"))
    shown = hints_used(p["id"])
    hints = []
    if shown:
        try:
            hints = get_hints(p)[:shown]
        except AIUnavailable:
            pass
    return render_template("olympiad/problem.html", comp=comp, comp_name=COMPETITIONS[comp], p=p,
                           hints=hints, p_known=get_p_known(current_user.id, skill_id(comp, p["topic"])))


@bp.route("/<comp>/hint", methods=["POST"])
@login_required
def hint(comp):
    p = by_id().get(request.form.get("problem_id", ""))
    if p is None or p["competition"] != comp:
        abort(400)
    try:
        get_hints(p)
    except AIUnavailable:
        return render_template("message.html", title="Hints are unavailable",
                               text="Please try again in a minute."), 503
    used = session.get("oly_hints", {})
    used[p["id"]] = min(used.get(p["id"], 0) + 1, 3)
    session["oly_hints"] = used
    return redirect(url_for("olympiad.practice", comp=comp, problem=p["id"]) + "#hints")


@bp.route("/<comp>/submit", methods=["POST"])
@login_required
def submit(comp):
    p = by_id().get(request.form.get("problem_id", ""))
    if p is None or p["competition"] != comp:
        abort(400)
    solution = (request.form.get("solution") or "").strip()[:MAX_SOLUTION_CHARS]
    if len(solution) < 10:
        return render_template("message.html", title="Write a bit more",
                               text="Explain your reasoning, not just the answer."), 400
    try:
        result = grade(p, solution, current_user)
    except AIUnavailable:
        return render_template("message.html", title="The grader is unavailable",
                               text="Go back: your solution is still in the box. Try submitting again in a minute."), 503

    sid = skill_id(comp, p["topic"])
    before = get_p_known(current_user.id, sid)
    used = hints_used(p["id"])
    solved = result["verdict"] == "correct"
    secs = seconds_since(request.form.get("shown_at"))
    if solved and used:
        # Hinted solve: no evidence about mastery, but keep the record of how they worked.
        after, counted = before, False
        db.session.add(Attempt(user_id=current_user.id, module="olympiad-hinted", skill_id=sid, item_id=p["id"],
                               correct=True, hints=used, seconds=secs))
        db.session.commit()
    else:
        after, counted = record_attempt(current_user.id, "olympiad", sid, p["id"], solved, hints=used,
                                        seconds=secs).p_known, True
    session.get("oly_hints", {}).pop(p["id"], None)
    session.modified = True
    return render_template("olympiad/result.html", comp=comp, comp_name=COMPETITIONS[comp], p=p,
                           solution=solution, result=result, before=before, after=after,
                           counted=counted, hints_used=used)
