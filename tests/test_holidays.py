"""Public holidays from the `holidays` library."""

from datetime import date

from custom_components.loadcast.holidays import public_holidays


def test_swedish_christmas_across_new_year() -> None:
    days = public_holidays("SE", date(2026, 12, 21), date(2027, 1, 8))
    # 26 December is a Saturday and left out, like every weekend day
    assert days == {
        date(2026, 12, 24),
        date(2026, 12, 25),
        date(2026, 12, 31),
        date(2027, 1, 1),
        date(2027, 1, 6),
    }


def test_country_without_de_facto_days() -> None:
    days = public_holidays("NO", date(2026, 5, 1), date(2026, 5, 31))
    # Labour Day, Ascension and Whit Monday; 17 May is a Sunday
    assert days == {date(2026, 5, 1), date(2026, 5, 14), date(2026, 5, 25)}


def test_unknown_or_missing_country_gives_no_holidays() -> None:
    assert public_holidays(None, date(2026, 1, 1), date(2026, 12, 31)) == frozenset()
    assert public_holidays("XX", date(2026, 1, 1), date(2026, 12, 31)) == frozenset()
