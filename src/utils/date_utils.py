import re
from datetime import datetime, timedelta
from src.core.enums import DateFilterGrandularity


def parse_date(text: str) -> datetime:
    text = re.sub(
        r"\s*\([^)]+\)\s*$", "", text
    ).strip()  # removes (UTC) at the enc of the text (Date)
    return datetime.strptime(text, "%a, %d %b %Y %H:%M:%S %z")


def get_date_cutoff(value: int, granularity: DateFilterGrandularity | None) -> datetime:
    """
    Returns a datetime cutoff based on the given value and granularity.
    Raises ValueError if granularity is unsupported.
    """
    if granularity == DateFilterGrandularity.DAYS:
        return datetime.now() - timedelta(days=value)
    elif granularity == DateFilterGrandularity.MONTHS:
        return datetime.now() - timedelta(days=30 * value)
    else:
        raise ValueError(f"Unsupported granularity: {granularity}")
