from sqlalchemy import create_engine, Column, Integer, DateTime, Boolean, Text
from sqlalchemy.orm import declarative_base, sessionmaker

from src.core.config import DATABASE_URL

Base = declarative_base()
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

class GmailMessage(Base):
    __tablename__ = "inbox"

    id = Column(Integer, primary_key=True, autoincrement=True)
    from_id = Column(Text, nullable=True)
    subject = Column(Text, nullable=True)
    received_date = Column(DateTime, nullable=True)
    is_read = Column(Boolean, default=False)
    folder = Column(Text, nullable=True)

    def __repr__(self):
        subject = self.subject or "No subject"
        from_id = self.from_id or "Unknown"
        date_str = (
            self.received_date.strftime("%Y-%m-%d %H:%M:%S")
            if self.received_date is not None
            else "No date"
        )
        read_status = "✓" if self.is_read is True else "✗"
        return f"<GmailMessage(subject='{subject}', from='{from_id}', date='{date_str}', read={read_status})>"
