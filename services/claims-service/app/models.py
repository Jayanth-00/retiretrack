import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Numeric, Text
from sqlalchemy.dialects.postgresql import UUID

from app.database import Base


class Claim(Base):
    __tablename__ = "claims"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    # No FK - participant-service owns participant data (ADR-0003)
    participant_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    claim_type = Column(String, nullable=False)  # hsa | fsa
    amount = Column(Numeric(10, 2), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String, nullable=False, default="submitted")
    # submitted -> under_review -> approved | denied
    submitted_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
