from enum import Enum


class Predicates(Enum):
    CONTAINS = "CONTAINS"
    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"
    LESS_THAN = "LESS_THAN"
    GREATER_THAN = "GREATER_THAN"


class FilterActions(Enum):
    MARK_AS_READ = "MARK_AS_READ"
    MARK_AS_UNREAD = "MARK_AS_UNREAD"
    MOVE_MESSAGE = "MOVE_MESSAGE"


class StrictMode(Enum):
    ALL = "ALL"
    ANY = "ANY"


class Folders(Enum):
    INBOX = "INBOX"
    SENT = "SENT"
    DRAFTS = "DRAFTS"
    SPAM = "SPAM"
    TRASH = "TRASH"
    IMPORTANT = "IMPORTANT"
    STARRED = "STARRED"


class FilterableFields(Enum):
    RECEIVED_DATE = "received_date"
    SUBJECT = "subject"
    FROM_ID = "from_id"


class DateFilterGrandularity(Enum):
    DAYS = "DAYS"
    MONTHS = "MONTHS"
