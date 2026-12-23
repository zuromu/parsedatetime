from datetime import date, datetime

import parsedatetime as pdt


def test_next_night_with_trailing_text():
    calendar = pdt.Calendar(constants=pdt.Constants(localeID='en_US'))
    result, _ = calendar.parseDT('next night at the concert',
                                 sourceTime=date(2016, 4, 13))

    assert result == datetime(2016, 4, 14, 21, 0)


def test_next_morning_with_trailing_text():
    calendar = pdt.Calendar(constants=pdt.Constants(localeID='en_US'))
    result, _ = calendar.parseDT('next morning at the concert',
                                 sourceTime=date(2016, 4, 13))

    assert result == datetime(2016, 4, 14, 6, 0)
