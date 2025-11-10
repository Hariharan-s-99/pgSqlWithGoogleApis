from typing import List, NotRequired, TypedDict, Union
from src.core.enums import (
    FilterActions,
    StrictMode,
    FilterableFields,
    Predicates,
    DateFilterGrandularity,
    Folders,
)


class FilterParam(TypedDict, total=False):
    granularity: DateFilterGrandularity


class Filter(TypedDict):
    field_name: FilterableFields
    predicate: Predicates
    value: Union[str, int]
    filterParams: NotRequired[FilterParam]


class ActionParam(TypedDict, total=False):
    toPath: Folders


class Rule(TypedDict):
    strict_mode: StrictMode
    action: FilterActions
    actionParams: NotRequired[ActionParam]
    filters: List[Filter]


RULES: list[Rule] = [
    {
        "strict_mode": StrictMode.ALL,
        "action": FilterActions.MARK_AS_UNREAD,
        "filters": [
            {
                "field_name": FilterableFields.FROM_ID,
                "predicate": Predicates.EQUALS,
                "value": "noreply@swiggy.in",
            },
            {
                "field_name": FilterableFields.RECEIVED_DATE,
                "predicate": Predicates.LESS_THAN,
                "value": 2,
                "filterParams": {"granularity": DateFilterGrandularity.DAYS},
            },
            {
                "field_name": FilterableFields.SUBJECT,
                "predicate": Predicates.CONTAINS,
                "value": "ATTACHED",
            },
        ],
    },
    {
        "strict_mode": StrictMode.ANY,
        "action": FilterActions.MARK_AS_READ,
        "filters": [
            {
                "field_name": FilterableFields.FROM_ID,
                "predicate": Predicates.EQUALS,
                "value": "noreply@swiggy.in",
            },
            {
                "field_name": FilterableFields.SUBJECT,
                "predicate": Predicates.CONTAINS,
                "value": "NOT_MATCH",
            },
        ],
    },
    {
        "strict_mode": StrictMode.ANY,
        "action": FilterActions.MOVE_MESSAGE,
        "actionParams": {"toPath": Folders.STARRED},
        "filters": [
            {
                "field_name": FilterableFields.FROM_ID,
                "predicate": Predicates.EQUALS,
                "value": "noreply@swiggy.in",
            },
            {
                "field_name": FilterableFields.SUBJECT,
                "predicate": Predicates.CONTAINS,
                "value": "NOT_MATCH",
            },
        ],
    },
]
