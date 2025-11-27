from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.operator import Operator

router = APIRouter(prefix="/operators")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_operator(name: str, load_limit: int = 5, db: Session = Depends(get_db)):
    op = Operator(name=name, load_limit=load_limit)
    db.add(op)
    db.commit()
    db.refresh(op)
    return op

@router.get("/")
def list_operators(db: Session = Depends(get_db)):
    return db.query(Operator).all()

