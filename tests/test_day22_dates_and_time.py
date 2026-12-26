"""Tests for Day 22: Dates and Time."""

import unittest
from datetime import date, datetime, time, timedelta, timezone

from day22_dates_and_time import (
    add_business_days,
    add_days,
    add_minutes,
    age_on,
    business_days_between,
    convert_timezone,
    date_range,
    day_of_year,
    days_between,
    days_in_month,
    first_day_of_month,
    format_date,
    format_duration,
    format_time_12h,
    from_timestamp,
    is_leap_year,
    is_weekend,
    last_day_of_month,
    next_weekday,
    parse_date,
    parse_datetime,
    parse_time,
    quarter_of_date,
    safe_parse_date,
    split_duration,
    to_timestamp,
    weekday_name,
)

# 26 December 2026 is a Saturday; used as the fixed reference date.
SATURDAY = date(2026, 12, 26)


class TestFormattingAndParsing(unittest.TestCase):
    def test_format_date_default(self):
        self.assertEqual(format_date(SATURDAY), "26 December 2026")

    def test_format_date_custom(self):
        self.assertEqual(format_date(SATURDAY, "%Y-%m-%d"), "2026-12-26")
        self.assertEqual(format_date(SATURDAY, "%A"), "Saturday")

    def test_parse_date_default(self):
        self.assertEqual(parse_date("2026-12-26"), SATURDAY)

    def test_parse_date_custom_format(self):
        self.assertEqual(parse_date("26/12/2026", "%d/%m/%Y"), SATURDAY)

    def test_parse_date_invalid_raises(self):
        with self.assertRaises(ValueError):
            parse_date("2026-13-01")
        with self.assertRaises(ValueError):
            parse_date("not a date")

    def test_safe_parse_date(self):
        self.assertEqual(safe_parse_date("2026-12-26"), SATURDAY)
        self.assertIsNone(safe_parse_date("26/12/2026"))
        self.assertIsNone(safe_parse_date(""))

    def test_parse_datetime_iso(self):
        self.assertEqual(
            parse_datetime("2026-12-26T14:30:00"),
            datetime(2026, 12, 26, 14, 30),
        )

    def test_parse_time(self):
        self.assertEqual(parse_time("14:30"), time(14, 30))
        self.assertEqual(parse_time("09:05"), time(9, 5))

    def test_format_time_12h(self):
        self.assertEqual(format_time_12h(time(14, 30)), "02:30 PM")
        self.assertEqual(format_time_12h(time(9, 5)), "09:05 AM")
        self.assertEqual(format_time_12h(time(0, 0)), "12:00 AM")
        self.assertEqual(format_time_12h(time(12, 0)), "12:00 PM")


class TestDateArithmetic(unittest.TestCase):
    def test_days_between(self):
        self.assertEqual(days_between(SATURDAY, date(2027, 1, 1)), 6)
        self.assertEqual(days_between(SATURDAY, SATURDAY), 0)
        self.assertEqual(days_between(date(2027, 1, 1), SATURDAY), -6)

    def test_add_days(self):
        self.assertEqual(add_days(SATURDAY, 6), date(2027, 1, 1))
        self.assertEqual(add_days(SATURDAY, -26), date(2026, 11, 30))
        self.assertEqual(add_days(SATURDAY, 0), SATURDAY)

    def test_add_days_across_leap_day(self):
        self.assertEqual(add_days(date(2028, 2, 28), 1), date(2028, 2, 29))
        self.assertEqual(add_days(date(2027, 2, 28), 1), date(2027, 3, 1))


class TestAge(unittest.TestCase):
    def test_age_after_birthday(self):
        self.assertEqual(age_on(date(2004, 5, 10), SATURDAY), 22)

    def test_age_before_birthday(self):
        self.assertEqual(age_on(date(2004, 12, 31), SATURDAY), 21)

    def test_age_on_birthday(self):
        self.assertEqual(age_on(date(2004, 12, 26), SATURDAY), 22)

    def test_age_same_day_is_zero(self):
        self.assertEqual(age_on(SATURDAY, SATURDAY), 0)

    def test_age_before_birth_raises(self):
        with self.assertRaises(ValueError):
            age_on(date(2027, 1, 1), SATURDAY)


class TestWeekdaysAndMonths(unittest.TestCase):
    def test_is_weekend(self):
        self.assertTrue(is_weekend(SATURDAY))               # Saturday
        self.assertTrue(is_weekend(date(2026, 12, 27)))     # Sunday
        self.assertFalse(is_weekend(date(2026, 12, 28)))    # Monday

    def test_weekday_name(self):
        self.assertEqual(weekday_name(SATURDAY), "Saturday")
        self.assertEqual(weekday_name(date(2026, 12, 28)), "Monday")

    def test_is_leap_year(self):
        self.assertTrue(is_leap_year(2028))
        self.assertFalse(is_leap_year(2026))
        self.assertTrue(is_leap_year(2000))    # divisible by 400
        self.assertFalse(is_leap_year(1900))   # divisible by 100 only

    def test_days_in_month(self):
        self.assertEqual(days_in_month(2026, 12), 31)
        self.assertEqual(days_in_month(2026, 4), 30)
        self.assertEqual(days_in_month(2028, 2), 29)
        self.assertEqual(days_in_month(2027, 2), 28)

    def test_first_and_last_day_of_month(self):
        self.assertEqual(first_day_of_month(SATURDAY), date(2026, 12, 1))
        self.assertEqual(last_day_of_month(SATURDAY), date(2026, 12, 31))
        self.assertEqual(last_day_of_month(date(2028, 2, 10)), date(2028, 2, 29))

    def test_next_weekday(self):
        self.assertEqual(next_weekday(SATURDAY, 0), date(2026, 12, 28))  # Monday
        self.assertEqual(next_weekday(SATURDAY, 6), date(2026, 12, 27))  # Sunday
        # Same weekday means a full week later, not today.
        self.assertEqual(next_weekday(SATURDAY, 5), date(2027, 1, 2))

    def test_next_weekday_invalid(self):
        with self.assertRaises(ValueError):
            next_weekday(SATURDAY, 7)
        with self.assertRaises(ValueError):
            next_weekday(SATURDAY, -1)


class TestRangesAndBusinessDays(unittest.TestCase):
    def test_date_range_inclusive(self):
        self.assertEqual(
            date_range(SATURDAY, date(2026, 12, 29)),
            [date(2026, 12, 26), date(2026, 12, 27),
             date(2026, 12, 28), date(2026, 12, 29)],
        )

    def test_date_range_single_day(self):
        self.assertEqual(date_range(SATURDAY, SATURDAY), [SATURDAY])

    def test_date_range_reversed_is_empty(self):
        self.assertEqual(date_range(date(2026, 12, 29), SATURDAY), [])

    def test_business_days_between(self):
        # Sat 26, Sun 27, then Mon 28 - Thu 31: four business days.
        self.assertEqual(business_days_between(SATURDAY, date(2026, 12, 31)), 4)
        self.assertEqual(business_days_between(SATURDAY, SATURDAY), 0)
        self.assertEqual(
            business_days_between(date(2026, 12, 28), date(2026, 12, 28)), 1
        )

    def test_add_business_days_forward(self):
        friday = date(2026, 12, 25)
        self.assertEqual(add_business_days(friday, 1), date(2026, 12, 28))
        self.assertEqual(add_business_days(friday, 5), date(2027, 1, 1))

    def test_add_business_days_backward(self):
        monday = date(2026, 12, 28)
        self.assertEqual(add_business_days(monday, -1), date(2026, 12, 25))

    def test_add_business_days_zero(self):
        self.assertEqual(add_business_days(SATURDAY, 0), SATURDAY)


class TestDurations(unittest.TestCase):
    def test_add_minutes(self):
        self.assertEqual(
            add_minutes(datetime(2026, 12, 26, 14, 30), 45),
            datetime(2026, 12, 26, 15, 15),
        )

    def test_add_minutes_crosses_midnight(self):
        self.assertEqual(
            add_minutes(datetime(2026, 12, 26, 23, 45), 30),
            datetime(2026, 12, 27, 0, 15),
        )

    def test_split_duration(self):
        gap = timedelta(days=2, hours=3, minutes=4, seconds=5)
        self.assertEqual(split_duration(gap), (2, 3, 4, 5))
        self.assertEqual(split_duration(timedelta(0)), (0, 0, 0, 0))
        self.assertEqual(split_duration(timedelta(hours=25)), (1, 1, 0, 0))

    def test_split_duration_negative_raises(self):
        with self.assertRaises(ValueError):
            split_duration(timedelta(seconds=-1))

    def test_format_duration(self):
        gap = timedelta(days=2, hours=3, minutes=4, seconds=5)
        self.assertEqual(
            format_duration(gap), "2 days, 3 hours, 4 minutes, 5 seconds"
        )
        self.assertEqual(format_duration(timedelta(hours=1)), "1 hour")
        self.assertEqual(format_duration(timedelta(minutes=90)), "1 hour, 30 minutes")
        self.assertEqual(format_duration(timedelta(0)), "0 seconds")


class TestCalendarFacts(unittest.TestCase):
    def test_day_of_year(self):
        self.assertEqual(day_of_year(date(2026, 1, 1)), 1)
        self.assertEqual(day_of_year(date(2026, 12, 31)), 365)
        self.assertEqual(day_of_year(date(2028, 12, 31)), 366)  # leap year

    def test_quarter_of_date(self):
        self.assertEqual(quarter_of_date(date(2026, 1, 15)), 1)
        self.assertEqual(quarter_of_date(date(2026, 4, 1)), 2)
        self.assertEqual(quarter_of_date(date(2026, 8, 20)), 3)
        self.assertEqual(quarter_of_date(SATURDAY), 4)


class TestTimezonesAndTimestamps(unittest.TestCase):
    def setUp(self):
        self.pkt = timezone(timedelta(hours=5), "PKT")
        self.in_pkt = datetime(2026, 12, 26, 20, 2, tzinfo=self.pkt)

    def test_convert_timezone(self):
        in_utc = convert_timezone(self.in_pkt, timezone.utc)
        self.assertEqual(in_utc, datetime(2026, 12, 26, 15, 2, tzinfo=timezone.utc))
        # Same instant, different wall-clock reading.
        self.assertEqual(in_utc, self.in_pkt)

    def test_convert_timezone_naive_raises(self):
        with self.assertRaises(ValueError):
            convert_timezone(datetime(2026, 12, 26, 20, 2), timezone.utc)

    def test_timestamp_round_trip(self):
        stamp = to_timestamp(self.in_pkt)
        self.assertEqual(from_timestamp(stamp, self.pkt), self.in_pkt)
        self.assertEqual(
            from_timestamp(stamp),
            datetime(2026, 12, 26, 15, 2, tzinfo=timezone.utc),
        )

    def test_timestamp_epoch(self):
        epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
        self.assertEqual(to_timestamp(epoch), 0.0)
        self.assertEqual(from_timestamp(0), epoch)

    def test_to_timestamp_naive_raises(self):
        with self.assertRaises(ValueError):
            to_timestamp(datetime(2026, 12, 26, 20, 2))


if __name__ == "__main__":
    unittest.main()
