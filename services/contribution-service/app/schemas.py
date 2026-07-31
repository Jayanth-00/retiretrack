import uuid
from datetime import datetime, date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class AllocationCreate(BaseModel):
    fund_name: str
    allocation_percentage: Decimal = Field(gt=0, le=100)


class AllocationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    fund_name: str
    allocation_percentage: Decimal


class ContributionCreate(BaseModel):
    participant_id: uuid.UUID
    contribution_rate: Decimal = Field(gt=0, le=100)
    contribution_type: str  # pre_tax | roth | after_tax
    effective_date: date | None = None


class ContributionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    participant_id: uuid.UUID
    contribution_rate: Decimal
    contribution_type: str
    effective_date: date
    created_at: datetime
    allocations: list[AllocationResponse] = []


class ProjectionResponse(BaseModel):
    contribution_id: uuid.UUID
    annual_salary_assumed: Decimal
    annual_contribution_estimate: Decimal
    projected_10yr_value: Decimal
    assumptions: str
