from typing import Literal

from pydantic import BaseModel, Field




from typing import Literal


class TicketRequest(BaseModel):

    title:str = Field(
        min_length=3,
        max_length=100
    )

    priority: Literal[
        "LOW",
        "MEDIUM",
        "HIGH"
    ]

    status: Literal[
        "OPEN",
        "IN_PROGRESS",
        "RESOLVED"
    ]