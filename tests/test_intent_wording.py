"""Everyday ways of wording an instruction. Each one is read as what it says, or refused.

The agent acts on what the parser hands it, so a limit that is dropped or turned
round means items are touched that the person never meant.
"""
from __future__ import annotations

import pytest

from app.engine import parse_intent


def filters(intent: str) -> dict:
    return parse_intent(intent)["filters"]


@pytest.mark.parametrize("words", ["no more than", "not more than", "not over", "at most", "up to"])
def test_upper_limits_in_other_words(words):
    assert filters(f"clear items {words} £100") == {"max_amount": 100.0}


@pytest.mark.parametrize("words", ["no less than", "not under", "at least"])
def test_lower_limits_in_other_words(words):
    assert filters(f"escalate items {words} £5,000") == {"min_amount": 5000.0}
