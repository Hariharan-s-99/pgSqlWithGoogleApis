import re
from datetime import datetime

def parse_date(text: str) -> datetime:
    text = re.sub(r"\s*\([^)]+\)\s*$", "", text).strip() # removes (UTC) at the enc of the text (Date)
    return datetime.strptime(text, "%a, %d %b %Y %H:%M:%S %z")
