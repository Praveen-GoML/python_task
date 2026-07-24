from pydantic import BaseModel, Field
from typing import Literal
from uuid import UUID
from datetime import datetime


class TicketCreateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)

    description: str = Field(
        ...,
        min_length=5,
        max_length=1000
    )

    priority: Literal["LOW", "MEDIUM", "HIGH"] = "MEDIUM"
    status: Literal["OPEN", "IN_PROGRESS", "RESOLVED"] = "OPEN"


class TicketUpdateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)

    description: str = Field(
        ...,
        min_length=5,
        max_length=1000
    )

    priority: Literal["LOW", "MEDIUM", "HIGH"]
    status: Literal["OPEN", "IN_PROGRESS", "RESOLVED"]


class TicketResponse(BaseModel):
    id: UUID
    title: str
    description: str
    priority: str
    status: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }