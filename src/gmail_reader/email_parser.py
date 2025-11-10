import src.utils.email_utils as email_utils
import src.utils.date_utils as date_utils
from src.core.enums import Folders
from typing import Dict, TypedDict
from datetime import datetime


class InboxMessage(TypedDict, total=False):
    is_read: bool
    folder: Folders
    date: datetime
    sender: str
    subject: str


def parse_email(message: list[Dict[str, str]]) -> InboxMessage:
    inbox_message: InboxMessage = {}
    for entry in message:
        name = entry.get("name", "").lower()
        value = entry.get("value", "")
        match name:
            case "from":
                value = email_utils.parse_email_address(value)
            case "subject":
                value = email_utils.sanitize_email_subject(value)
            case "date":
                value = date_utils.parse_date(value)
        inbox_message[name] = value
    inbox_message["folder"] = Folders.INBOX
    inbox_message["is_read"] = False
    return inbox_message
