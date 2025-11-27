from sqlalchemy.orm import Session
from app.models.lead import Lead

class LeadService:
    def get_or_create(self, db: Session, external_id: str):
        lead = db.query(Lead).filter(Lead.external_id == external_id).first()
        if lead:
            return lead

        lead = Lead(external_id=external_id)
        db.add(lead)
        db.commit()
        db.refresh(lead)
        return lead

