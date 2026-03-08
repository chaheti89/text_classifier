from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re

app = FastAPI(title="Text Classifier", description="Classifies text into health, finance, emergency, or general")


class TextInput(BaseModel):
    text: str

class CategoryOutput(BaseModel):
    category: str


# Keyword rules

RULES: list[tuple[str, list[str]]] = [
    ("emergency", [
        "fire", "flood", "earthquake", "accident", "crash", "explosion",
        "evacuate", "911", "ambulance", "help me", "drowning", "bleeding",
        "unconscious", "attack", "disaster", "hurricane", "tornado",
        "emergency", "rescue", "trapped", "missing", "kidnap", "threat",
        "bomb", "shooting", "stabbing", "overdose", "poisoning", "choking",
        "heart attack", "stroke", "seizure", "collapsed", "not breathing",
        "gas leak", "chemical spill", "wildfire", "tsunami", "avalanche",
        "landslide", "riot", "hostage", "terror", "sinking", "mayday",
        "sos", "critical", "life threatening", "severe injury", "burning",
    ]),
    ("health", [
         "fever", "headache", "pain", "sick", "nausea", "vomit", "cough",
        "cold", "flu", "infection", "doctor", "hospital", "medicine",
        "prescription", "symptom", "diagnosis", "cancer", "diabetes",
        "blood pressure", "allergy", "fatigue", "dizzy", "injury", "wound",
        "clinic", "pharmacy", "surgery", "therapy", "treatment", "patient",
        "nurse", "physician", "specialist", "consultant", "checkup",
        "vaccination", "vaccine", "immunization", "mental health", "anxiety",
        "depression", "stress", "insomnia", "migraine", "asthma", "arthritis",
        "cholesterol", "obesity", "diet", "nutrition", "vitamin", "supplement",
        "heartburn", "constipation", "diarrhea", "rash", "swelling", "bruise",
        "fracture", "sprain", "recovery", "rehab", "physiotherapy",
        "blood test", "urine test", "xray", "mri", "scan", "ultrasound",
        "icu", "emergency room", "ward", "discharge", "admission", "dosage",
        "side effects", "chronic", "acute", "inflammation", "virus", "bacteria",
        "covid", "pandemic", "epidemic", "quarantine", "isolation", "mask",
        "hygiene", "sanitize", "wellness", "dental", "teeth", "eye", "vision",
        "hearing", "skin", "hair loss", "thyroid", "kidney", "liver", "lung",
    ]),
    ("finance", [
         "money", "bank", "loan", "debt", "credit", "investment", "stock",
        "salary", "tax", "insurance", "mortgage", "budget", "expense",
        "income", "profit", "loss", "invoice", "payment", "interest rate",
        "cryptocurrency", "bitcoin", "wallet", "funds", "portfolio",
        "finance", "financial", "economy", "economic", "inflation", "deflation",
        "recession", "gdp", "market", "share", "dividend", "equity", "bond",
        "mutual fund", "etf", "hedge fund", "venture capital", "startup funding",
        "ipo", "trading", "forex", "currency", "exchange rate", "gold", "silver",
        "commodity", "real estate", "property", "rent", "lease", "down payment",
        "emi", "interest", "principal", "collateral", "guarantor", "credit score",
        "credit card", "debit card", "net banking", "upi", "transaction", "transfer",
        "withdrawal", "deposit", "savings", "account", "balance", "statement",
        "audit", "accountant", "balance sheet", "cash flow", "revenue", "turnover",
        "valuation", "acquisition", "merger", "bankruptcy", "liquidation", "subsidy",
        "grant", "pension", "provident fund", "retirement", "annuity", "premium",
        "claim", "policy", "underwriting", "brokerage", "commission", "fee",
        "surcharge", "gst", "vat", "customs", "duty", "tariff", "rebate", "refund",
    ]),
    ("general", [
        "weather", "news", "sports", "movie", "music", "food", "travel",
        "hotel", "restaurant", "shopping", "fashion", "technology", "gaming",
        "education", "science", "history", "politics", "culture", "art",
        "book", "recipe", "fitness", "yoga", "meditation", "hobby",
        "photography", "coding", "software", "internet", "social media",
        "hello", "hi", "hey", "good morning", "good night", "how are you",
        "what is", "who is", "where is", "when is", "why is", "how to",
        "tell me", "explain", "describe", "define", "meaning", "translate",
        "weather today", "temperature", "forecast", "climate", "season",
        "cricket", "football", "basketball", "tennis", "hockey", "golf",
        "olympics", "world cup", "tournament", "match", "score", "player",
        "actor", "actress", "singer", "celebrity", "award", "oscar", "grammy",
        "series", "episode", "show", "documentary", "anime", "cartoon",
        "recipe", "cook", "bake", "ingredient", "cuisine", "dish", "meal",
        "breakfast", "lunch", "dinner", "snack", "dessert", "drink",
        "flight", "train", "bus", "cab", "ticket", "booking", "visa", "passport",
        "tourist", "sightseeing", "landmark", "museum", "park", "beach",
        "college", "university", "school", "exam", "course", "degree",
        "lecture", "assignment", "project", "research", "study", "learn",
        "phone", "laptop", "computer", "app", "website", "update", "install",
        "password", "login", "account", "profile", "settings", "notification",
        "instagram", "twitter", "facebook", "youtube", "whatsapp", "telegram",
        "joke", "fun", "game", "quiz", "riddle", "story", "poem", "quote",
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


# endpoint

@app.post("/analyze", response_model=CategoryOutput)
def analyze(payload: TextInput):
    if not payload.text.strip():
        raise HTTPException(status_code=400, detail="text field cannot be empty")

    category = classify(payload.text)
    return CategoryOutput(category=category)



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
