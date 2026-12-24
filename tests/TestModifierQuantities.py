# -*- coding: utf-8 -*-
"""
Test numeric quantities after modifiers
"""
import datetime

import parsedatetime as pdt


def test_last_years_go_back():
    # "last 2 years" used to go forward because the quantity was parsed
    # without applying the modifier direction (#384).
    source = datetime.datetime(2026, 12, 23, 10, 0)
    cases = [
        ('last 2 years', datetime.datetime(2024, 12, 23, 10, 0)),
        ('previous 2 years', datetime.datetime(2024, 12, 23, 10, 0)),
        ('before 2 years', datetime.datetime(2024, 12, 23, 10, 0)),
        ('last 1 year', datetime.datetime(2025, 12, 23, 10, 0)),
        ('next 2 years', datetime.datetime(2028, 12, 23, 10, 0)),
    ]
    for phrase, expected in cases:
        result, _ = pdt.Calendar().parseDT(phrase, source)
        assert result == expected, (phrase, result)
