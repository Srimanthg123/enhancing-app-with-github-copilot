from fastapi import FastAPI
from app.schemas import ConceptRequest
from app.services import save_explanation
from app.database import engine, Base

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Study Buddy API")


@app.post("/explain/store")
def explain_and_store(request: ConceptRequest):
    explanation_text = f"Explanation for {request.concept}"

    record = save_explanation(
        concept=request.concept,
        explanation=explanation_text
    )

    return {
        "id": record.id,
        "concept": record.concept,
        "explanation": record.explanation
    }