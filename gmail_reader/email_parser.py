from datetime import datetime
from typing import Dict, TypedDict
from enum import Enum
import utils.email_utils as email_utils
import utils.date_utils as date_utils


class FolderType(Enum):
    INBOX = "INBOX"
    SENT = "SENT"
    DRAFTS = "DRAFTS"
    SPAM = "SPAM"
    TRASH = "TRASH"
    IMPORTANT = "IMPORTANT"
    STARRED = "STARRED"


class InboxMessage(TypedDict, total=False):
    is_read: bool
    folder: FolderType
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
    inbox_message["folder"] = FolderType.INBOX
    inbox_message["is_read"] = False
    return inbox_message
