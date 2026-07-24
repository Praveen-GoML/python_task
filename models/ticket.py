import uuid
from datetime import datetime
from enum import Enum as PyEnum

from sqlalchemy import String, Enum, DateTime, Text, UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from db.base import Base


class PriorityEnum(str, PyEnum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class StatusEnum(str, PyEnum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"


class Ticket(Base):

    __tablename__ = "tickets"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    priority: Mapped[PriorityEnum] = mapped_column(
        Enum(
            PriorityEnum,
            name="priority_enum",
            values_callable=lambda x: [e.value for e in x]
        ),
        default=PriorityEnum.MEDIUM,
        nullable=False
    )

    status: Mapped[StatusEnum] = mapped_column(
        Enum(
            StatusEnum,
            name="status_enum",
            values_callable=lambda x: [e.value for e in x]
        ),
        default=StatusEnum.OPEN,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )