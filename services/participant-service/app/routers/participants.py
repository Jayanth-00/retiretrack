import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/participants", tags=["participants"])


@router.post("", response_model=schemas.ParticipantResponse, status_code=201)
def enroll_participant(payload: schemas.ParticipantCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Participant).filter(models.Participant.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="A participant with this email already exists")

    participant = models.Participant(**payload.model_dump())
    db.add(participant)
    db.commit()
    db.refresh(participant)
    return participant


@router.get("", response_model=list[schemas.ParticipantResponse])
def list_participants(db: Session = Depends(get_db)):
    return db.query(models.Participant).all()


@router.get("/{participant_id}", response_model=schemas.ParticipantResponse)
def get_participant(participant_id: uuid.UUID, db: Session = Depends(get_db)):
    participant = db.get(models.Participant, participant_id)
    if not participant:
        raise HTTPException(status_code=404, detail="Participant not found")
    return participant


@router.post(
    "/{participant_id}/beneficiaries",
    response_model=schemas.BeneficiaryResponse,
    status_code=201,
)
def add_beneficiary(
    participant_id: uuid.UUID, payload: schemas.BeneficiaryCreate, db: Session = Depends(get_db)
):
    participant = db.get(models.Participant, participant_id)
    if not participant:
        raise HTTPException(status_code=404, detail="Participant not found")

    beneficiary = models.Beneficiary(participant_id=participant_id, **payload.model_dump())
    db.add(beneficiary)
    db.commit()
    db.refresh(beneficiary)
    return beneficiary
