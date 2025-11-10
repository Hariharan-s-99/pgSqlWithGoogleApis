from src.core.db import Base, engine, Session, GmailMessage
from src.gmail_reader.gmail_client import read_inbox
from src.gmail_reader.email_parser import parse_email
from src.core.enums import Folders
import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    session = Session()
    try:
        Base.metadata.create_all(engine)
        for message in read_inbox():
            parsed_email = parse_email(message)
            email_record = GmailMessage(
                from_id=parsed_email.get("from", ""),
                subject=parsed_email.get("subject", ""),
                received_date=parsed_email.get("date"),
                folder=parsed_email.get("folder", Folders.INBOX).value,
                is_read=parsed_email.get("is_read", False),
            )

            exists = (
                session.query(GmailMessage)
                .filter_by(from_id=email_record.from_id, subject=email_record.subject)
                .first()
            )
            if exists:
                logging.info(f"Skipping existing email {repr(email_record)}")
                continue

            logging.info(f"Inserting email {repr(email_record)}")
            session.add(email_record)
        session.commit()
        logging.info("All emails inserted successfully")
    except Exception as e:
        session.rollback()
        logging.error(f"Error inserting records: {e}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
