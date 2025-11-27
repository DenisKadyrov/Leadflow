from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.source import Source
from app.models.weight import OperatorSourceWeight

router = APIRouter(prefix="/sources")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_source(name: str, db: Session = Depends(get_db)):
    s = Source(name=name)
    db.add(s)
    db.commit()
    db.refresh(s)
    return s

@router.post("/{source_id}/weights")
def assign_weight(source_id: int, operator_id: int, weight: int, db: Session = Depends(get_db)):
    obj = OperatorSourceWeight(
        operator_id=operator_id, source_id=source_id, weight=weight
    )
    db.add(obj)
    db.commit()
    return {"status": "ok"}

