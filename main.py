from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI()

class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
def home():
    return {"message": "Backend is working"}

@app.post("/chat")
def chat(req: ChatRequest):
    api_key = os.getenv("GEMINI_API_KEY")
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }
    body = {
        "contents": [{"parts": [{"text": req.prompt}]}]
    }
    response = requests.post(url, headers=headers, json=body)
    data = response.json()
    try:
        answer = data["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return {"error": data}
    return {"answer": answer}
