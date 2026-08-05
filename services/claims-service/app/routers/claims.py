import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/claims", tags=["claims"])

# The state machine: which statuses can move to which
VALID_TRANSITIONS = {
    "submitted": {"under_review"},
    "under_review": {"approved", "denied"},
    "approved": set(),   # terminal
    "denied": set(),     # terminal
}


@router.post("", response_model=schemas.ClaimResponse, status_code=201)
def submit_claim(payload: schemas.ClaimCreate, db: Session = Depends(get_db)):
    claim = models.Claim(
        participant_id=payload.participant_id,
        claim_type=payload.claim_type,
        amount=payload.amount,
        description=payload.description,
    )
    db.add(claim)
    db.commit()
    db.refresh(claim)
    return claim


@router.get("/participant/{participant_id}", response_model=list[schemas.ClaimResponse])
def get_claims_for_participant(participant_id: uuid.UUID, db: Session = Depends(get_db)):
    return (
        db.query(models.Claim)
        .filter(models.Claim.participant_id == participant_id)
        .order_by(models.Claim.submitted_at.desc())
        .all()
    )


@router.get("/{claim_id}", response_model=schemas.ClaimResponse)
def get_claim(claim_id: uuid.UUID, db: Session = Depends(get_db)):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")
    return claim


@router.patch("/{claim_id}/status", response_model=schemas.ClaimResponse)
def update_claim_status(
    claim_id: uuid.UUID, payload: schemas.ClaimStatusUpdate, db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    allowed = VALID_TRANSITIONS.get(claim.status, set())
    if payload.status not in allowed:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid transition: {claim.status} -> {payload.status}. "
                   f"Allowed from '{claim.status}': {sorted(allowed) or 'none (terminal status)'}",
        )

    claim.status = payload.status
    db.commit()
    db.refresh(claim)
    return claim
