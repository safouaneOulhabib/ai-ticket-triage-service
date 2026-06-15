from fastapi import FastAPI

from app.config import settings
from app.routes import ask_routes, ticket_routes

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
)

app.include_router(ask_routes.router)
app.include_router(ticket_routes.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/config-check")
def config_check():
    return {
        "app_name": settings.app_name,
        "has_groq_api_key": settings.groq_api_key is not None,
        "groq_base_url": settings.groq_base_url,
        "groq_model": settings.groq_model,
    }