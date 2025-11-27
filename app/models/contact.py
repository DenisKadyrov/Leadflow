from sqlalchemy import Column, Integer, ForeignKey, DateTime
from datetime import datetime
from app.db import Base

class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True)
    lead_id = Column(Integer, ForeignKey("leads.id"))
    operator_id = Column(Integer, ForeignKey("operators.id"), nullable=True)
    source_id = Column(Integer, ForeignKey("sources.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

