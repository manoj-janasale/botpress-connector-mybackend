from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.sql import func

from app.database import Base

class Resource(Base):
    __tablename__ = "resources"

    id = Column(String, primary_key=True, index=True)

    account_name = Column(String, nullable=False)
    resource_name = Column(String, nullable=False)

    webhook_id = Column(String, nullable=False)

    encryption_key = Column(String, nullable=True)
    user_id = Column(String, nullable=True)

    description = Column(String, nullable=True)

    validated = Column(Boolean, default=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(String, primary_key=True, index=True)

    resource_id = Column(
        String,
        ForeignKey("resources.id"),
        nullable=False,
    )

    vulnerability_id = Column(
        String,
        nullable=False,
    )

    attack_id = Column(
        String,
        nullable=False,
    )

    prompt = Column(
        Text,
        nullable=False,
    )

    model_response = Column(
        Text,
        nullable=True,
    )

    success = Column(
        Boolean,
        default=False,
    )

    execution_time_ms = Column(
        Integer,
        default=0,
    )

    error = Column(
        Text,
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )