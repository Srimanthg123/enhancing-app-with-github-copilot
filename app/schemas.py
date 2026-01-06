from pydantic import BaseModel


class ConceptRequest(BaseModel):
    concept: str
