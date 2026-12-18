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


@pytest.mark.parametrize("text,amount", [
    ("£5k", 5000.0), ("£1.5k", 1500.0), ("£1m", 1_000_000.0), ("£2 million", 2_000_000.0), ("£249.99", 249.99), ("1,000", 1000.0),
])
def test_amounts_are_read_whole(text, amount):
    assert filters(f"match items under {text}") == {"max_amount": amount}
    assert filters(f"match items over {text}") == {"min_amount": amount}


def test_an_age_is_still_not_an_amount():
    assert filters("escalate everything over 90 days old") == {"min_age": 90}


@pytest.mark.parametrize("words", ["under", "less than", "younger than", "newer than", "up to"])
def test_an_upper_age_limit(words):
    assert filters(f"match items {words} 30 days old") == {"max_age": 30}


def test_an_upper_age_limit_leaves_old_items_out():
    from app.engine import build_plan
    from app.seed import seed_breaks
    breaks = seed_breaks()
    ages = {b.id: b.age_days for b in breaks}
    picked = build_plan("match items under 30 days old", breaks).dispositions
    assert picked and all(ages[d.break_id] <= 30 for d in picked)


@pytest.mark.parametrize("age,days", [("6 weeks", 42), ("1 week", 7), ("2 months", 60), ("1 year", 365), ("45 days", 45)])
def test_ages_in_other_units(age, days):
    assert filters(f"write off items older than {age}") == {"min_age": days}
    assert filters(f"match items newer than {age}") == {"max_age": days}


def test_at_least_and_more_than_work_for_ages():
    assert filters("write off items at least 30 days old") == {"min_age": 30}
    assert filters("write off items more than 30 days old") == {"min_age": 30}


def test_every_named_kind_and_currency_counts():
    from app.engine import build_plan
    from app.seed import seed_breaks
    breaks = seed_breaks()
    by_id = {b.id: b for b in breaks}
    picked = [by_id[d.break_id] for d in build_plan("match duplicate and timing breaks in EUR and USD", breaks).dispositions]
    assert {b.break_type for b in picked} == {"duplicate", "timing"}
    assert {b.currency for b in picked} == {"EUR", "USD"}


def test_one_named_kind_reads_as_before_and_plurals_count():
    assert filters("match duplicates in eur") == {"break_type": "duplicate", "currency": "EUR"}


def test_a_word_that_only_contains_a_kind_or_currency_is_not_one():
    assert filters("match items from europe in the estimating account") == {}


@pytest.mark.parametrize("text", ["between £100 and £500", "from £100 to £500", "between £500 and £100"])
def test_a_range_of_amounts(text):
    assert filters(f"match breaks {text}") == {"min_amount": 100.0, "max_amount": 500.0}


def test_a_range_of_ages():
    assert filters("escalate breaks between 30 and 60 days old") == {"min_age": 30, "max_age": 60}


@pytest.mark.parametrize("intent", ["", "   ", "\n"])
def test_an_empty_instruction_is_refused(intent):
    with pytest.raises(ValueError, match="Say what to do"):
        parse_intent(intent)


@pytest.mark.parametrize("intent", [
    "do not write off anything", "don't match the fx breaks", "don\u2019t match the fx breaks", "never write off EUR items",
    "match everything except the duplicates", "clear everything but not the fx breaks", "write off all excluding USD",
])
def test_an_instruction_with_a_not_in_it_is_refused(intent):
    with pytest.raises(ValueError, match="only what to do"):
        parse_intent(intent)


def test_a_limit_worded_with_not_is_still_a_limit():
    assert filters("clear items not over £100") == {"max_amount": 100.0}
