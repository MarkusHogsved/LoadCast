"""Public holidays, which the model treats as weekend days."""

from __future__ import annotations

from datetime import date
from functools import lru_cache
import logging

_LOGGER = logging.getLogger(__name__)


@lru_cache(maxsize=4)  # the range moves once a day, the model refits hourly
def public_holidays(country: str | None, first: date, last: date) -> frozenset[date]:
    """Weekday public holidays in ``country``, ``first`` to ``last`` (inclusive).

    Those on a Saturday or Sunday are left out: they are weekend days anyway.

    Days off in practice without being statutory (Christmas Eve in Sweden)
    are included where the library marks them ``de_facto``; half days are not.
    Only nation-wide holidays: Home Assistant knows the country, not the
    region. Blocking (imports the country's calendar), so call it in the
    executor. Without a known country the result is empty, which leaves the
    plain weekday/weekend model.
    """
    if not country:
        return frozenset()
    try:
        import holidays  # noqa: PLC0415 - slow import, keep it off the event loop

        years = range(first.year, last.year + 1)
        supported = holidays.country_holidays(country).supported_categories
        categories = [c for c in ("public", "de_facto") if c in supported]
        found = holidays.country_holidays(
            country, years=years, categories=categories or None
        )
    except Exception as err:  # noqa: BLE001 - the forecast works without holidays
        _LOGGER.warning("No public holidays for %s: %s", country, err)
        return frozenset()
    return frozenset(d for d in found if first <= d <= last and d.weekday() < 5)
