from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.auth import router as auth_router
from app.api.routes.tickets import router as ticket_router




app = FastAPI(
    title="Enterprise AI Support Assistant",
    description="AI-powered enterprise support platform",
    version="1.0.0",
)

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(ticket_router)