from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    title: str = Field(..., min_length=5, max_length=255)
    description: str = Field(..., min_length=10)
    priority: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ] = "Medium"
    category: Literal[
        "Docker",
        "Database",
        "Networking",
        "LLM",
        "Deployment",
        "Authentication",
        "Other"
    ] = "Other"


class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    priority: str
    category: str
    created_at: datetime

    class Config:
        from_attributes = True
