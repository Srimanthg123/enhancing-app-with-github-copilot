from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Explanation


def save_explanation(concept: str, explanation: str):
    db: Session = SessionLocal()
    try:
        record = Explanation(
            concept=concept,
            explanation=explanation
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        return record
    finally:
        db.close()