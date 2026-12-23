from datetime import datetime

import pytest

import parsedatetime as pdt


@pytest.mark.parametrize('phrase, expected', [
    ('tomorrow end of day', datetime(2025, 1, 1, 17)),
    ('end of day tomorrow', datetime(2025, 1, 1, 17)),
    ('yesterday end of day', datetime(2024, 12, 30, 17)),
])
def test_end_of_day_with_relative_day(phrase, expected):
    cal = pdt.Calendar(constants=pdt.Constants(localeID='en_US'))
    result, context = cal.parse(phrase, datetime(2024, 12, 31, 13, 35))

    assert result == expected.timetuple()
    assert context.hasDate and context.hasTime


@pytest.mark.parametrize('phrase, expected', [
    ('end of day next friday', datetime(2027, 1, 1, 17)),
    ('next friday end of day', datetime(2027, 1, 1, 17)),
    ('end of day last friday', datetime(2026, 12, 18, 17)),
    ('last friday end of day', datetime(2026, 12, 18, 17)),
    ('end of day next week', datetime(2026, 12, 30, 17)),
    ('end of day friday 3pm', datetime(2026, 12, 25, 15)),
])
def test_end_of_day_with_weekday_or_next_week(phrase, expected):
    cal = pdt.Calendar(constants=pdt.Constants(localeID='en_US'))
    result, context = cal.parse(phrase, datetime(2026, 12, 23, 10, 0))

    assert result == expected.timetuple()
    assert context.hasDate and context.hasTime
