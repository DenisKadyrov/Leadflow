import random
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.operator import Operator
from app.models.weight import OperatorSourceWeight
from app.models.contact import Contact

class AssignerService:

    def get_operator_load(self, db: Session, operator_id: int) -> int:
        return db.query(func.count(Contact.id)).filter(
            Contact.operator_id == operator_id
        ).scalar()

    def choose_operator(self, db: Session, source_id: int):
        items = (
            db.query(OperatorSourceWeight, Operator)
            .join(Operator, Operator.id == OperatorSourceWeight.operator_id)
            .filter(OperatorSourceWeight.source_id == source_id)
            .all()
        )

        available = []
        for weight, operator in items:
            load = self.get_operator_load(db, operator.id)
            if operator.is_active and load < operator.load_limit:
                available.append((operator, weight.weight))

        if not available:
            return None

        total = sum(w for _, w in available)
        r = random.uniform(0, total)
        upto = 0
        for operator, weight in available:
            if upto + weight >= r:
                return operator
            upto += weight

        return None

