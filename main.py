import uvicorn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Initialize NLTK VADER
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

app = FastAPI()
sia = SentimentIntensityAnalyzer()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_vibe_logic(text):
    text_lower = text.lower().strip()
    scores = sia.polarity_scores(text)
    compound = scores['compound']

    # --- 1. TOP PRIORITY: REMINDER ---
    reminder_triggers = [
        "reminder", "deadline", "attendance", "due", "fill", 
        "form", "register", "last day", "action required", "status"
    ]
    if any(word in text_lower for word in reminder_triggers):
        return "Reminder"

    # --- 2. JOBS ---
    job_keywords = [
        "intern", "software engineer", "developer", "hiring", 
        "opening", "job", "career", "naukri", "sde", "mlops"
    ]
    if any(word in text_lower for word in job_keywords):
        return "Jobs"

    # --- 3. EVENT ---
    event_triggers = [
        "session", "workshop", "hackathon", "hacktu", "meetup", 
        "venue", "today at", "happening today", "recruitment notice",
        "lecture", "seminar", "organizing" # Added lecture/seminar for TIET Health emails
    ]
    if any(word in text_lower for word in event_triggers):
        return "Event"

    # --- 4. PASSIVE-AGGRESSIVE (The "Safety" Fix) ---
    # We only trigger this if it actually mentions a deadline/timing issue
    pa_triggers = ["clearly", "liberty", "assuming", "invitation", "on time"]
    if compound <= -0.15 or any(word in text_lower for word in pa_triggers):
        # This nested IF prevents "Health Awareness" from being marked PA
        if any(x in text_lower for x in ["deadline", "passed", "late", "missing"]):
            return "Passive-Aggressive"

    # --- 5. NEUTRAL (Promotions) ---
    promo_triggers = ["off", "sale", "discount", "newsletter", "promotion", "deals", "digest", "recommendation"]
    if any(word in text_lower for word in promo_triggers):
        return "Neutral"

    # --- 6. WHOLESOME & FRIENDLY ---
    if compound >= 0.4:
        return "Wholesome"
    
    friendly_triggers = ["connection", "follow", "request", "coffee", "hey", "cheers"]
    if 0.1 <= compound < 0.4 or any(word in text_lower for word in friendly_triggers):
        return "Friendly"

    return "Neutral"

@app.post("/analyze")
async def analyze_email(request: Request):
    data = await request.json()
    subject_text = data.get("text", "")
    vibe = get_vibe_logic(subject_text)
    return {"vibe": vibe}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)