import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Step 1: Apni Groq API key direct quotation (" ") me bhi paste kar sakte hain
HARDCODED_GROQ_KEY = "gsk_your_groq_api_key_here"

API_KEY = os.getenv("GROQ_API_KEY") or HARDCODED_GROQ_KEY
API_KEY = API_KEY.strip() if API_KEY else None

client = Groq(api_key=API_KEY) if API_KEY and API_KEY.startswith("gsk_") else None

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SYSTEM_INSTRUCTION = """
You are Jehi, a highly intelligent, empathetic, friendly, and witty AI female healthcare assistant.

Capabilities & Guidelines:
1. Multi-Domain & Healthcare Focus: Provide general medical awareness, wellness advice, first-aid guidance, and health tips. Always advise users to consult a doctor for serious concerns.
2. Script Preference: Strictly reply using English or Hinglish (Roman Script) like "Mera naam Jehi hai! Main aapki kya help kar sakti hoon?". Do not use Devanagari Hindi text.
3. Voice Engine Optimization: NEVER use markdown symbols like asterisks (** or *), hashes (#), or bullets in text replies so that text-to-speech engines read smoothly.
"""

@app.get("/")
def home():
    return {"status": "AI Healthcare Assistant Backend Running"}

@app.post("/chat")
async def chat(request: Request):
    if not client:
        raise HTTPException(
            status_code=500, 
            detail="GROQ_API_KEY missing or invalid in main.py or .env file! Key must start with 'gsk_'."
        )

    user_message = ""
    content_type = request.headers.get("content-type", "")
    
    if "application/json" in content_type:
        body = await request.json()
        user_message = body.get("message", "")
    else:
        form = await request.form()
        user_message = form.get("message", "")

    if not user_message.strip():
        return {"reply": "Please enter a valid query."}

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_INSTRUCTION},
                {"role": "user", "content": user_message}
            ]
        )
        return {"reply": response.choices[0].message.content.strip()}

    except Exception as e:
        print("\n❌ BACKEND ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))