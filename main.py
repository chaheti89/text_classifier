from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re

app = FastAPI(title="Text Classifier", description="Classifies text into health, finance, emergency, or general")


# --- Request / Response shapes ---

class TextInput(BaseModel):
    text: str

class CategoryOutput(BaseModel):
    category: str


# --- Keyword rules (order matters — emergency is checked first) ---

RULES: list[tuple[str, list[str]]] = [
    ("emergency", [
        "fire", "flood", "earthquake", "accident", "crash", "explosion",
        "evacuate", "911", "ambulance", "help me", "drowning", "bleeding",
        "unconscious", "attack", "disaster", "hurricane", "tornado",
    ]),
    ("health", [
        "fever", "headache", "pain", "sick", "nausea", "vomit", "cough",
        "cold", "flu", "infection", "doctor", "hospital", "medicine",
        "prescription", "symptom", "diagnosis", "cancer", "diabetes",
        "blood pressure", "allergy", "fatigue", "dizzy", "injury", "wound",
    ]),
    ("finance", [
        "money", "bank", "loan", "debt", "credit", "investment", "stock",
        "salary", "tax", "insurance", "mortgage", "budget", "expense",
        "income", "profit", "loss", "invoice", "payment", "interest rate",
        "cryptocurrency", "bitcoin", "wallet", "funds", "portfolio",
    ]),
]


def classify(text: str) -> str:
    normalized = text.lower()
    # strip punctuation so "help!" still matches "help"
    normalized = re.sub(r"[^\w\s]", " ", normalized)

    for category, keywords in RULES:
        if any(kw in normalized for kw in keywords):
            return category

    return "general"


# --- Endpoint ---

@app.post("/analyze", response_model=CategoryOutput)
def analyze(payload: TextInput):
    if not payload.text.strip():
        raise HTTPException(status_code=400, detail="text field cannot be empty")

    category = classify(payload.text)
    return CategoryOutput(category=category)


# --- Quick sanity check when run directly ---

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)