"""Day 22: Dates and Time.

Python's standard-library ``datetime`` module handles dates, times
and the gaps between them::

    from datetime import date, datetime, time, timedelta

    date(2026, 12, 26)                 # a calendar day
    time(14, 30)                       # a time of day (2:30 PM)
    datetime(2026, 12, 26, 14, 30)     # both together
    timedelta(days=7)                  # a duration / gap

Key ideas used below:
- ``date.today()`` / ``datetime.now()`` — the current day / moment
- ``strftime`` turns a date into text with format codes such as
  ``%Y`` (2026), ``%m`` (12), ``%d`` (26), ``%B`` (December),
  ``%A`` (Saturday), ``%H:%M`` (14:30)
- ``strptime`` does the reverse: text back into a date
- ``fromisoformat`` parses ISO text like ``"2026-12-26"`` or
  ``"2026-12-26T14:30:00"`` without writing format codes
- Adding or subtracting a ``timedelta`` moves a date forwards or
  backwards; subtracting two dates gives a ``timedelta`` whose
  ``.days`` is the gap between them
- ``weekday()`` numbers Monday as 0 ... Sunday as 6
- A datetime with a ``tzinfo`` (for example ``timezone.utc``) is
  "aware" and knows its timezone; without one it is "naive".
  Aware datetimes can be converted between timezones with
  ``astimezone`` and turned into Unix timestamps with
  ``timestamp()``

Every function here takes its dates as arguments instead of
reading the clock itself, so the results are exact and testable.
Only the ``main()`` demo looks at today's date.
"""

import calendar
from datetime import date, datetime, time, timedelta, timezone

__all__ = [
    "format_date",
    "parse_date",
    "safe_parse_date",
    "parse_datetime",
    "parse_time",
    "format_time_12h",
    "days_between",
    "add_days",
    "age_on",
    "is_weekend",
    "weekday_name",
    "is_leap_year",
    "days_in_month",
    "first_day_of_month",
    "last_day_of_month",
    "next_weekday",
    "date_range",
    "business_days_between",
    "add_business_days",
    "add_minutes",
    "split_duration",
    "format_duration",
    "day_of_year",
    "quarter_of_date",
    "convert_timezone",
    "to_timestamp",
    "from_timestamp",
]


def format_date(day, fmt="%d %B %Y"):
    """Format a date as text, e.g. ``"26 December 2026"`` by default."""
    return day.strftime(fmt)


def parse_date(text, fmt="%Y-%m-%d"):
    """Parse text into a date. Raises ``ValueError`` if it does not fit."""
    return datetime.strptime(text, fmt).date()


def safe_parse_date(text, fmt="%Y-%m-%d"):
    """Like ``parse_date`` but return ``None`` instead of raising."""
    try:
        return parse_date(text, fmt)
    except (ValueError, TypeError):
        return None


def parse_datetime(text):
    """Parse ISO text like ``"2026-12-26T14:30:00"`` into a datetime."""
    return datetime.fromisoformat(text)


def parse_time(text, fmt="%H:%M"):
    """Parse text like ``"14:30"`` into a time of day."""
    return datetime.strptime(text, fmt).time()


def format_time_12h(moment):
    """Format a time in 12-hour style, e.g. ``time(14, 30)`` -> ``"02:30 PM"``."""
    return moment.strftime("%I:%M %p")


def days_between(start, end):
    """Whole days from ``start`` to ``end`` (negative if end is earlier)."""
    return (end - start).days


def add_days(day, count):
    """Return the date ``count`` days after ``day`` (negative goes back)."""
    return day + timedelta(days=count)


def age_on(birth_date, on_date):
    """Age in whole years on ``on_date``; the birthday must have happened."""
    if on_date < birth_date:
        raise ValueError("on_date is before birth_date")
    years = on_date.year - birth_date.year
    birthday_passed = (on_date.month, on_date.day) >= (
        birth_date.month,
        birth_date.day,
    )
    if not birthday_passed:
        years -= 1
    return years


def is_weekend(day):
    """True for Saturday and Sunday (weekday numbers 5 and 6)."""
    return day.weekday() >= 5


def weekday_name(day):
    """Full weekday name, e.g. ``"Saturday"``."""
    return day.strftime("%A")


def is_leap_year(year):
    """True if ``year`` has a 29th of February."""
    return calendar.isleap(year)


def days_in_month(year, month):
    """Number of days in the given month (28-31)."""
    return calendar.monthrange(year, month)[1]


def first_day_of_month(day):
    """The 1st of the month ``day`` falls in."""
    return day.replace(day=1)


def last_day_of_month(day):
    """The final day of the month ``day`` falls in."""
    return day.replace(day=days_in_month(day.year, day.month))


def next_weekday(day, weekday):
    """Next date strictly after ``day`` with the given weekday (Mon=0).

    If ``day`` already is that weekday, the answer is a week later.
    """
    if not 0 <= weekday <= 6:
        raise ValueError("weekday must be between 0 (Monday) and 6 (Sunday)")
    ahead = (weekday - day.weekday()) % 7
    if ahead == 0:
        ahead = 7
    return day + timedelta(days=ahead)


def date_range(start, end):
    """Every date from ``start`` to ``end``, both included.

    Empty list when ``end`` is before ``start``.
    """
    total = (end - start).days
    if total < 0:
        return []
    return [start + timedelta(days=offset) for offset in range(total + 1)]


def business_days_between(start, end):
    """Count Monday-Friday days from ``start`` to ``end``, both included."""
    return sum(1 for day in date_range(start, end) if not is_weekend(day))


def add_business_days(day, count):
    """Move ``count`` business days (Mon-Fri) forwards or backwards.

    Weekends are skipped. A count of 0 returns ``day`` unchanged,
    even if it is a weekend.
    """
    step = 1 if count > 0 else -1
    remaining = abs(count)
    current = day
    while remaining:
        current += timedelta(days=step)
        if not is_weekend(current):
            remaining -= 1
    return current


def add_minutes(moment, minutes):
    """Return the datetime ``minutes`` after ``moment`` (may cross midnight)."""
    return moment + timedelta(minutes=minutes)


def split_duration(duration):
    """Break a non-negative timedelta into (days, hours, minutes, seconds)."""
    if duration < timedelta(0):
        raise ValueError("duration must not be negative")
    total_seconds = int(duration.total_seconds())
    days, remainder = divmod(total_seconds, 86_400)
    hours, remainder = divmod(remainder, 3_600)
    minutes, seconds = divmod(remainder, 60)
    return days, hours, minutes, seconds


def format_duration(duration):
    """Readable duration, e.g. ``"2 days, 3 hours, 4 minutes, 5 seconds"``.

    Zero parts are skipped, except that a zero duration reads
    ``"0 seconds"``.
    """
    days, hours, minutes, seconds = split_duration(duration)
    parts = []
    for value, unit in (
        (days, "day"),
        (hours, "hour"),
        (minutes, "minute"),
        (seconds, "second"),
    ):
        if value:
            suffix = "" if value == 1 else "s"
            parts.append(f"{value} {unit}{suffix}")
    return ", ".join(parts) if parts else "0 seconds"


def day_of_year(day):
    """Position of the day within its year: 1 for 1 January."""
    return day.timetuple().tm_yday


def quarter_of_date(day):
    """Calendar quarter of the date: 1, 2, 3 or 4."""
    return (day.month - 1) // 3 + 1


def convert_timezone(moment, tz):
    """Convert an aware datetime into timezone ``tz``, same instant.

    Raises ``ValueError`` for a naive datetime, which does not say
    which timezone it is in, so converting it would be a guess.
    """
    if moment.tzinfo is None:
        raise ValueError("datetime is naive; attach a tzinfo first")
    return moment.astimezone(tz)


def to_timestamp(moment):
    """Unix timestamp (seconds since 1970-01-01 UTC) of an aware datetime."""
    if moment.tzinfo is None:
        raise ValueError("datetime is naive; attach a tzinfo first")
    return moment.timestamp()


def from_timestamp(timestamp, tz=timezone.utc):
    """Aware datetime for a Unix timestamp, in timezone ``tz``."""
    return datetime.fromtimestamp(timestamp, tz=tz)


def main():
    """Small demo of the functions above, using fixed example dates."""
    today = date.today()
    print("Today:", format_date(today), f"({weekday_name(today)})")
    print("Weekend today?", is_weekend(today))

    start = parse_date("2026-12-26")
    print("\nParsed:", start, "->", format_date(start, "%A, %d %b %Y"))
    print("Safe parse of bad text:", safe_parse_date("26/12/2026"))
    print("Parsed with format:", parse_date("26/12/2026", "%d/%m/%Y"))
    print("ISO datetime:", parse_datetime("2026-12-26T14:30:00"))
    print("Time:", parse_time("14:30"), "->", format_time_12h(time(14, 30)))

    new_year = date(2027, 1, 1)
    print("\nDays from 26 Dec 2026 to New Year:", days_between(start, new_year))
    print("30 days after 26 Dec 2026:", add_days(start, 30))
    print("Age of someone born 2004-05-10 on 2026-12-26:",
          age_on(date(2004, 5, 10), start))

    print("\n2028 is a leap year?", is_leap_year(2028))
    print("Days in February 2028:", days_in_month(2028, 2))
    print("First/last day of Dec 2026:",
          first_day_of_month(start), "/", last_day_of_month(start))
    print("Next Monday after Sat 26 Dec 2026:", next_weekday(start, 0))
    print("Date range:", date_range(start, date(2026, 12, 29)))
    print("Business days 26-31 Dec 2026:",
          business_days_between(start, date(2026, 12, 31)))
    print("5 business days after Fri 25 Dec 2026:",
          add_business_days(date(2026, 12, 25), 5))

    meeting = datetime(2026, 12, 26, 23, 45)
    print("\nMeeting + 30 minutes:", add_minutes(meeting, 30))
    gap = timedelta(days=2, hours=3, minutes=4, seconds=5)
    print("Split duration:", split_duration(gap))
    print("Formatted duration:", format_duration(gap))
    print("Day of year / quarter of 26 Dec 2026:",
          day_of_year(start), "/", quarter_of_date(start))

    pkt = timezone(timedelta(hours=5), "PKT")
    in_pkt = datetime(2026, 12, 26, 20, 2, tzinfo=pkt)
    in_utc = convert_timezone(in_pkt, timezone.utc)
    print("\n20:02 PKT is", in_utc.strftime("%H:%M"), "UTC")
    stamp = to_timestamp(in_pkt)
    print("Timestamp:", stamp, "-> back to", from_timestamp(stamp, pkt))


if __name__ == "__main__":
    main()
