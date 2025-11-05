from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Enzcore API Live @ enzcore.com/dark"}

@app.get("/leaks")
def leaks():
    return [
        {"id": 1, "match": "AKIA1234567890", "score": 95, "source": "Pastebin", "url": "https://pastebin.com/abc"},
        {"id": 2, "match": "ghp_abc123", "score": 88, "source": "Telegram", "url": "https://t.me/leak"}
    ]
