from sqlalchemy import Column, Integer, String, Boolean
from app.db import Base

class Operator(Base):
    __tablename__ = "operators"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    load_limit = Column(Integer, default=5)

