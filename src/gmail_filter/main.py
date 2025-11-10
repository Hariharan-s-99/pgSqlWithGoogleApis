import logging

from sqlalchemy import update, and_, or_

from src.core.db import Base, engine, Session as DBSession, GmailMessage
from src.core.enums import (
    FilterActions,
    Folders,
    StrictMode,
    Predicates,
    FilterableFields,
)
from src.gmail_filter.rules import RULES, Filter, Rule
from src.utils.date_utils import get_date_cutoff

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_model_field(field_name: FilterableFields, model=GmailMessage):
    field_mapping = {
        FilterableFields.RECEIVED_DATE: model.received_date,
        FilterableFields.SUBJECT: model.subject,
        FilterableFields.FROM_ID: model.from_id,
    }
    field = field_mapping.get(field_name)
    if field is None:
        raise ValueError(f"Unsupported field: {field_name}")
    return field


def apply_filter(filter: Filter, model=GmailMessage):
    field_name = filter["field_name"]
    value = filter["value"]
    predicate = filter["predicate"]

    if field_name == FilterableFields.RECEIVED_DATE:
        if predicate in (Predicates.EQUALS, Predicates.NOT_EQUALS, Predicates.CONTAINS):
            raise Exception(f"{predicate.name} not supported for RECEIVED_DATE")
    else:
        if predicate in (Predicates.LESS_THAN, Predicates.GREATER_THAN):
            raise Exception(f"{predicate.name} is only supported for RECEIVED_DATE")

    field = get_model_field(field_name, model)

    if field_name == FilterableFields.RECEIVED_DATE and predicate in (
        Predicates.LESS_THAN,
        Predicates.GREATER_THAN,
    ):
        value = int(value)
        cutoff = get_date_cutoff(
            value, filter.get("filterParams", {}).get("granularity")
        )
        comparison_value = cutoff if cutoff is not None else value
        return (
            field < comparison_value
            if predicate == Predicates.LESS_THAN
            else field > comparison_value
        )

    match predicate:
        case Predicates.EQUALS:
            return field == value
        case Predicates.NOT_EQUALS:
            return field != value
        case Predicates.CONTAINS:
            return field.ilike(f"%{value}%")
        case _:
            raise ValueError(f"Unsupported predicate: {predicate}")


def build_rule_filter(rule: Rule, model):
    conditions = [apply_filter(filter, model) for filter in rule["filters"]]
    match rule["strict_mode"]:
        case StrictMode.ALL:
            return and_(*conditions)
        case StrictMode.ANY:
            return or_(*conditions)
        case _:
            raise ValueError(f"Unsupported strict mode: {rule['strict_mode']}")


def apply_rule(rule: Rule, model=GmailMessage):
    condition = build_rule_filter(rule, model)
    match rule["action"]:
        case FilterActions.MARK_AS_READ:
            query = update(model).where(condition).values(is_read=True)
        case FilterActions.MARK_AS_UNREAD:
            query = update(model).where(condition).values(is_read=False)
        case FilterActions.MOVE_MESSAGE:
            to_path = rule.get("actionParams", {}).get("toPath")
            if not to_path or not isinstance(to_path, Folders):
                raise ValueError("MOVE_MESSAGE requires a valid toPath")
            query = update(model).where(condition).values(folder=to_path.value)
        case _:
            raise ValueError(f"Unsupported action: {rule['action']}")

    logging.info(f"Prepared rule: {rule['action'].name}")
    return query


def main():
    session = DBSession()
    try:
        Base.metadata.create_all(engine)
        rule = RULES[2]
        try:
            query = apply_rule(rule)
            session.execute(query)
            session.commit()
            logging.info(f"Applied rule: {rule['action'].name}")
        except Exception as e:
            session.rollback()
            logging.error(f"Failed to apply rule '{rule['action'].name}': {e}")

    except Exception as e:
        session.rollback()
        logging.error(f"Error initializing database or applying rules: {e}")
    finally:
        session.close()
        logging.info("Finished applying all rules.")


if __name__ == "__main__":
    main()