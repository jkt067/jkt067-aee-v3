"""Writing and checking AI-generated multiple-choice questions.

A wrong answer key is the worst thing a study app can show a student, so no
AI-written question is served until a second, stronger model has solved it
independently (without seeing the key) and reached the same answer.

Each question also carries a one-line "why not" for every wrong choice, so a
student who picks a wrong answer learns what mistake leads there.
"""
import re

from .ai import CAREFUL, FAST, AIUnavailable, ask_json
from .governance import review

LETTERS = "ABCD"

STYLE_RULES = (
    "Rules: Exactly one choice is correct. Every wrong choice must be a mistake a real student makes "
    "(a common misconception or a calculation slip), never a joke or obviously silly option. "
    "Avoid 'all of the above' and 'none of the above'. Write math in plain Unicode (x², √x, ≤, →, H₂O), "
    "never LaTeX or markdown. Double-check spelling and every calculation before answering. "
    "The explanation states the reasoning cleanly once; never write 'wait', 'actually' or correct yourself in it."
)

FORMAT = (
    'Return only JSON: {"prompt": string, "choices": exactly 4 strings starting "A) ", "B) ", "C) ", "D) ", '
    '"correct_answer": one letter, "explanation": 2-3 sentences on why the right answer is right, '
    '"why_wrong": {"<letter of each wrong choice>": one sentence naming the mistake that leads to that choice}}'
)

SOLVER_SYSTEM = (
    "You are checking a practice question before students see it. Solve it carefully yourself, step by step "
    "in your head, then decide which choice is correct. Also check that exactly one choice is defensible (no two "
    "choices mean the same thing or are mathematically equal), and that the question is clearly worded and "
    "spelled correctly. Return only JSON: "
    '{"answer": "A"|"B"|"C"|"D", "only_one_correct": true|false, "clear": true|false, "note": "short reason"}'
)

FEEDBACK_CHECK_SYSTEM = (
    "You are checking the feedback a student will see after a practice question. The correct answer is given. "
    "Check every factual and mathematical statement in the explanation and in each 'why not' line. Flag "
    "anything false, misleading, or inconsistent with the question (for example citing a formula the question "
    "doesn't use). Return only JSON: {\"accurate\": true|false, \"problem\": \"short description or empty\"}"
)

SELF_CORRECTION = re.compile(r"\b(wait|actually,|hold on|let me re|recalculat|hmm)\b", re.I)


def clean(data: dict) -> dict:
    """Check the shape of a generated question; raise AIUnavailable if it's not usable."""
    choices = data.get("choices")
    answer = str(data.get("correct_answer", "")).strip().upper()[:1]
    ok = (isinstance(data.get("prompt"), str) and len(data["prompt"]) >= 20
          and isinstance(choices, list) and len(choices) == 4
          and all(isinstance(c, str) and c.startswith(f"{L})") for c, L in zip(choices, LETTERS))
          and answer in LETTERS)
    if not ok:
        raise AIUnavailable("The AI wrote a question in the wrong format")
    bodies = [re.sub(r"\s+", "", c[3:]).lower() for c in choices]
    if len(set(bodies)) < 4:
        raise AIUnavailable("Two choices are the same")
    explanation = (data.get("explanation") or "").strip()
    if SELF_CORRECTION.search(explanation):
        raise AIUnavailable("The explanation corrected itself midway")
    why_wrong = data.get("why_wrong") if isinstance(data.get("why_wrong"), dict) else {}
    why_wrong = {k.strip().upper()[:1]: str(v).strip() for k, v in why_wrong.items()
                 if k.strip().upper()[:1] in LETTERS and k.strip().upper()[:1] != answer and str(v).strip()}
    return {"prompt": data["prompt"].strip(), "choices": choices, "correct_answer": answer,
            "explanation": explanation, "why_wrong": why_wrong}


def feedback_check(q: dict) -> bool:
    """True if the explanation and the why-not lines are accurate."""
    why = "\n".join(f"Why not {k}: {v}" for k, v in sorted(q.get("why_wrong", {}).items()))
    try:
        verdict = ask_json(FEEDBACK_CHECK_SYSTEM,
                           f"{q['prompt']}\n" + "\n".join(q["choices"]) + f"\nCorrect answer: {q['correct_answer']}"
                           f"\n\nExplanation: {q['explanation']}\n{why}", model=CAREFUL, max_tokens=300)
    except AIUnavailable:
        return False
    if verdict.get("accurate") is False:
        _log(f"feedback rejected: {str(verdict.get('problem', ''))[:200]}")
        return False
    return True


def _log(msg):
    try:
        from flask import current_app
        current_app.logger.warning("[QCHECK] %s", msg)
    except Exception:
        pass


def solve_check(q: dict) -> bool:
    """True if an independent solver agrees with the key and finds the question clean."""
    try:
        verdict = ask_json(SOLVER_SYSTEM, q["prompt"] + "\n" + "\n".join(q["choices"]), model=CAREFUL,
                           max_tokens=300)
    except AIUnavailable:
        return False
    answer = str(verdict.get("answer", "")).strip().upper()[:1]
    ok = answer == q["correct_answer"] and verdict.get("only_one_correct") is not False \
        and verdict.get("clear") is not False
    if not ok:
        _log(f"solver rejected (key {q['correct_answer']}, solver {answer}, one_correct "
             f"{verdict.get('only_one_correct')}, clear {verdict.get('clear')}): {verdict.get('note', '')[:200]}")
    return ok


def write(system: str, request: str, where: str, tries: int = 3, max_tokens: int = 900, model: str = FAST) -> dict:
    """Write a question, check it independently, and retry if the check fails."""
    last = None
    for attempt in range(tries):
        # If the fast writer keeps failing the checks (it slips on multi-step math), the last
        # try uses the careful model instead of giving up.
        writer = CAREFUL if attempt == tries - 1 and tries > 1 else model
        try:
            q = clean(ask_json(f"{system}\n\n{STYLE_RULES}\n\n{FORMAT}", request, model=writer,
                               max_tokens=max_tokens))
        except AIUnavailable as exc:
            last = exc
            continue
        if solve_check(q) and feedback_check(q):
            q["explanation"] = review(q["explanation"], where=where)
            q["verified"] = True
            return q
        last = AIUnavailable("The answer check disagreed with the key")
    raise last or AIUnavailable("Couldn't write a question")
