import uuid
from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/contributions", tags=["contributions"])

ASSUMED_ANNUAL_GROWTH_RATE = Decimal("0.07")  # 7%, simplistic flat assumption
PROJECTION_YEARS = 10


@router.post("", response_model=schemas.ContributionResponse, status_code=201)
def create_contribution(payload: schemas.ContributionCreate, db: Session = Depends(get_db)):
    contribution = models.Contribution(
        participant_id=payload.participant_id,
        contribution_rate=payload.contribution_rate,
        contribution_type=payload.contribution_type,
        effective_date=payload.effective_date,
    )
    db.add(contribution)
    db.commit()
    db.refresh(contribution)
    return contribution


@router.get("/{participant_id}", response_model=list[schemas.ContributionResponse])
def get_contributions_for_participant(participant_id: uuid.UUID, db: Session = Depends(get_db)):
    contributions = (
        db.query(models.Contribution)
        .filter(models.Contribution.participant_id == participant_id)
        .all()
    )
    return contributions


@router.post(
    "/{contribution_id}/allocations",
    response_model=schemas.ContributionResponse,
    status_code=201,
)
def add_allocation(
    contribution_id: uuid.UUID, payload: schemas.AllocationCreate, db: Session = Depends(get_db)
):
    contribution = db.query(models.Contribution).filter(models.Contribution.id == contribution_id).first()
    if not contribution:
        raise HTTPException(status_code=404, detail="Contribution not found")

    existing_total = sum(a.allocation_percentage for a in contribution.allocations)
    if existing_total + payload.allocation_percentage > 100:
        raise HTTPException(
            status_code=400,
            detail=f"Allocations would exceed 100% (currently at {existing_total}%)",
        )

    allocation = models.InvestmentAllocation(
        contribution_id=contribution_id,
        fund_name=payload.fund_name,
        allocation_percentage=payload.allocation_percentage,
    )
    db.add(allocation)
    db.commit()
    db.refresh(contribution)
    return contribution


@router.get("/{contribution_id}/projection", response_model=schemas.ProjectionResponse)
def get_projection(
    contribution_id: uuid.UUID,
    annual_salary: Decimal = Decimal("60000"),
    db: Session = Depends(get_db),
):
    contribution = db.query(models.Contribution).filter(models.Contribution.id == contribution_id).first()
    if not contribution:
        raise HTTPException(status_code=404, detail="Contribution not found")

    annual_contribution = annual_salary * (contribution.contribution_rate / Decimal("100"))

    # Future value of a series of equal annual contributions (ordinary annuity),
    # assuming a flat annual growth rate and no salary increases - simplistic on purpose.
    rate = ASSUMED_ANNUAL_GROWTH_RATE
    future_value = annual_contribution * (
        ((1 + rate) ** PROJECTION_YEARS - 1) / rate
    )

    return schemas.ProjectionResponse(
        contribution_id=contribution.id,
        annual_salary_assumed=annual_salary,
        annual_contribution_estimate=annual_contribution.quantize(Decimal("0.01")),
        projected_10yr_value=future_value.quantize(Decimal("0.01")),
        assumptions=f"Flat {rate*100}% annual growth, no salary increase, {PROJECTION_YEARS}-year horizon",
    )
