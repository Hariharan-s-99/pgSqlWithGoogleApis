from email.utils import parseaddr
import bleach
import emoji
import ftfy
import re


# Sanitized subject string safe for database storage
def sanitize_email_subject(text: str, max_length: int = 255) -> str:
    if not text:
        return ""

    # 1. Fix text encoding issues
    text = ftfy.fix_text(text)

    # 2. Remove HTML tags and prevent XSS attacks
    text = bleach.clean(text, tags=[], attributes={}, strip=True)

    # 3. Remove control characters except whitespace
    text = "".join(ch for ch in text if ch.isprintable() or ch.isspace())

    # 4. Remove emojis
    text = emoji.replace_emoji(text, replace="")

    # 5. Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    # 6. Strip and enforce length limit
    text = text.strip()[:max_length]

    return text


# removes prefix <emailaddr> -> emailaddr
def parse_email_address(text: str) -> str:
    return parseaddr(text)[1]
