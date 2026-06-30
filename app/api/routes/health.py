from fastapi import APIRouter
from sqlalchemy import text

from app.database.database import engine

router = APIRouter(
    prefix="",
    tags=["Health"]
)


@router.get("/")
def root():
    return {
        "project": "Enterprise AI Support Assistant",
        "status": "Running",
        "version": "1.0.0"
    }


@router.get("/health")
def health():
    return {
        "status": "healthy"
    }


@router.get("/db-health")
def db_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "database": "Connected"
        }

    except Exception as e:
        return {
            "database": "Connection Failed",
            "error": str(e)
        }