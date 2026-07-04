from fastapi import FastAPI

from backend.api.health import router as health_router
from backend.api.chat import router as chat_router

app = FastAPI(
    title="Enterprise Insight AI",
    description="Enterprise AI Decision Intelligence Platform",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(chat_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Enterprise Insight AI",
        "status": "Running"
    }