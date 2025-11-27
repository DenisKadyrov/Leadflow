from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.services.assigner import AssignerService
from app.services.leads import LeadService
from app.models.contact import Contact

router = APIRouter(prefix="/contacts")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

assigner = AssignerService()
lead_service = LeadService()

@router.post("/")
def create_contact(external_lead_id: str, source_id: int, db: Session = Depends(get_db)):
    lead = lead_service.get_or_create(db, external_lead_id)
    operator = assigner.choose_operator(db, source_id)

    contact = Contact(
        lead_id=lead.id,
        operator_id=operator.id if operator else None,
        source_id=source_id
    )

    db.add(contact)
    db.commit()
    db.refresh(contact)

    return {
        "contact_id": contact.id,
        "lead_id": lead.id,
        "operator": operator.name if operator else None,
        "source_id": source_id
    }

