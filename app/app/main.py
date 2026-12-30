from fastapi import FastAPI
from datetime import datetime

app = FastAPI(
    title="Hermes AI",
    description="Multi-Agent AI System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "name": "Hermes AI",
        "status": "online",
        "message": "Hermes AI Server is running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "time": datetime.utcnow().isoformat()
    }

@app.get("/agents")
def agents():
    return {
        "agents": [
            {"name": "Main Agent", "status": "ready"},
            {"name": "Research Agent", "status": "ready"},
            {"name": "Worker Agent", "status": "ready"}
        ]
    }
