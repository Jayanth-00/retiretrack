import uuid
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ClaimCreate(BaseModel):
    participant_id: uuid.UUID
    claim_type: Literal["hsa", "fsa"]
    amount: Decimal = Field(gt=0)
    description: str | None = None


class ClaimStatusUpdate(BaseModel):
    status: Literal["under_review", "approved", "denied"]


class ClaimResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    participant_id: uuid.UUID
    claim_type: str
    amount: Decimal
    description: str | None
    status: str
    submitted_at: datetime
    updated_at: datetime
