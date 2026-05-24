from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class Enquiry(Base):
    __tablename__ = "enquiries"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String)
    channel = Column(String)
    message = Column(Text)

    status = Column(String, default="open")

    sop_matched = Column(String, nullable=True)
    suggested_response = Column(Text, nullable=True)

    escalation_reason = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)


class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True)
    enquiry_id = Column(Integer, ForeignKey("enquiries.id"))
    event = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)