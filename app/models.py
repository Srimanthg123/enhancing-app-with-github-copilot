from sqlalchemy import Column, Integer, String
from app.database import Base


class Explanation(Base):
    __tablename__ = "explanations"

    id = Column(Integer, primary_key=True, index=True)
    concept = Column(String, nullable=False)
    explanation = Column(String, nullable=False)