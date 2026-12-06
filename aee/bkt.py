"""Bayesian Knowledge Tracing (BKT).

BKT keeps one number per student per skill: p_known, the probability the
student knows that skill. Every time they answer a question, it updates the
number in two steps.

Step 1, learn from the answer (Bayes' rule). A right answer could mean the
student knows it, or that they guessed. A wrong answer could mean they don't
know it, or that they knew it and slipped. So:

    if correct:
        p = p_known * (1 - slip) / (p_known * (1 - slip) + (1 - p_known) * guess)
    if wrong:
        p = p_known * slip / (p_known * slip + (1 - p_known) * (1 - guess))

Step 2, allow for learning. Practicing a question can teach the skill, so a
student who didn't know it before may know it now:

    p_known_next = p + (1 - p) * learn

The four parameters:
    init   chance a student already knows the skill before practicing
    learn  chance they learn it from one practice question
    guess  chance of a right answer without knowing it (about 0.25 for 4 choices)
    slip   chance of a wrong answer even though they know it

This model came from Corbett and Anderson (1994) at Carnegie Mellon.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class BKTParams:
    # Fitted on every training student in five public datasets: 16,628 students, 1,964,115
    # answers (research/round5.py), checked on 6,758 other students (679,540 answers).
    # Against the textbook guesses this used to hold (0.2 / 0.15 / 0.25 / 0.1): AUC 0.696 ->
    # 0.729, log loss 0.630 -> 0.585, and "Solid" went from 79.5% to 82.0% right afterward.
    # The old numbers said 89% when students were right 79%; these are within 2 points everywhere.
    init: float = 0.627
    learn: float = 0.02
    guess: float = 0.325
    slip: float = 0.173


DEFAULT = BKTParams()
MASTERY_THRESHOLD = 0.95  # above this, we treat the skill as likely mastered


def posterior(p_known: float, correct: bool, params: BKTParams = DEFAULT) -> float:
    """Step 1: update p_known using the evidence from one answer."""
    if correct:
        knew_it = p_known * (1 - params.slip)
        didnt = (1 - p_known) * params.guess
    else:
        knew_it = p_known * params.slip
        didnt = (1 - p_known) * (1 - params.guess)
    return knew_it / (knew_it + didnt)


def update(p_known: float, correct: bool, params: BKTParams = DEFAULT) -> float:
    """Both steps: evidence from the answer, then the chance they learned from it."""
    p = posterior(p_known, correct, params)
    return p + (1 - p) * params.learn


def is_mastered(p_known: float) -> bool:
    return p_known >= MASTERY_THRESHOLD
