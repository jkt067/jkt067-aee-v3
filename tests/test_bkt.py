"""Checks on the BKT math, including one worked by hand."""
import pytest

from aee import bkt

TEXTBOOK = bkt.BKTParams(0.2, 0.15, 0.25, 0.1)  # hand-checkable numbers for the worked examples


def test_worked_example_correct_answer():
    # Start at 0.2. Right answer:
    #   posterior = 0.2*0.9 / (0.2*0.9 + 0.8*0.25) = 0.18 / 0.38 = 0.4737
    #   then learn: 0.4737 + 0.5263*0.15 = 0.5526
    assert bkt.posterior(0.2, True, TEXTBOOK) == pytest.approx(0.18 / 0.38)
    assert bkt.update(0.2, True, TEXTBOOK) == pytest.approx(0.5526, abs=1e-4)


def test_worked_example_wrong_answer():
    # Start at 0.2. Wrong answer:
    #   posterior = 0.2*0.1 / (0.2*0.1 + 0.8*0.75) = 0.02 / 0.62 = 0.0323
    #   then learn: 0.0323 + 0.9677*0.15 = 0.1774
    assert bkt.update(0.2, False, TEXTBOOK) == pytest.approx(0.1774, abs=1e-4)


def test_right_answers_raise_and_wrong_answers_lower():
    p = 0.5
    assert bkt.posterior(p, True) > p
    assert bkt.posterior(p, False) < p


def test_repeated_right_answers_reach_mastery():
    p = bkt.DEFAULT.init
    for _ in range(4):
        p = bkt.update(p, True)
    assert bkt.is_mastered(p)


def test_one_lucky_guess_is_not_mastery():
    assert not bkt.is_mastered(bkt.update(bkt.DEFAULT.init, True))


def test_stays_a_probability():
    for p in (0.0001, 0.5, 0.9999):
        for correct in (True, False):
            assert 0 < bkt.update(p, correct) < 1
