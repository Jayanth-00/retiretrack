"""
These are the forms the API actually accepts and returns. A field
missing or wrong-typed here gets rejected before it ever reaches the
database — that validation is the whole point of splitting this from
models.py.
"""
import uuid
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class BeneficiaryCreate(BaseModel):
    name: str
    relationship_type: str
    allocation_percentage: float


class BeneficiaryResponse(BeneficiaryCreate):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    participant_id: uuid.UUID


class ParticipantCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    employer_id: str
    plan_type: str  # 401k, 403b, 457
    enrollment_date: date


class ParticipantResponse(ParticipantCreate):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    status: str
    created_at: datetime
    beneficiaries: list[BeneficiaryResponse] = []
