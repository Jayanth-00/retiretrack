import uuid
from datetime import datetime, date

from sqlalchemy import Column, String, ForeignKey, DateTime, Date, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


class Contribution(Base):
    __tablename__ = "contributions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    # No FK here on purpose - participant-service owns that data (database-per-service, ADR-0003)
    participant_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    contribution_rate = Column(Numeric(5, 2), nullable=False)  # e.g. 6.00 = 6%
    contribution_type = Column(String, nullable=False)  # pre_tax | roth | after_tax
    effective_date = Column(Date, nullable=False, default=date.today)
    created_at = Column(DateTime, default=datetime.utcnow)

    allocations = relationship(
        "InvestmentAllocation", back_populates="contribution", cascade="all, delete-orphan"
    )


class InvestmentAllocation(Base):
    __tablename__ = "investment_allocations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    contribution_id = Column(UUID(as_uuid=True), ForeignKey("contributions.id"), nullable=False)
    fund_name = Column(String, nullable=False)
    allocation_percentage = Column(Numeric(5, 2), nullable=False)  # e.g. 40.00 = 40%

    contribution = relationship("Contribution", back_populates="allocations")
