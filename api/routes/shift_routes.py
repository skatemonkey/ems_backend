from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from api.database import get_db
from api.schemas.shift import ShiftCreate, ShiftUpdate, ShiftRead
from api.services.shift_service import ShiftService

from fastapi import Query
from datetime import date
from typing import Optional

router = APIRouter(prefix="/shifts", tags=["Shifts"])


def get_service(db: Session = Depends(get_db)) -> ShiftService:
    return ShiftService(db)


@router.get("/", response_model=List[ShiftRead])
def list_shifts(service: ShiftService = Depends(get_service)):
    return service.list_shifts()

@router.get("/week", response_model=List[ShiftRead])
def get_weekly_shifts(
        start_date: date = Query(..., description="Week start date, YYYY-MM-DD"),
        end_date: Optional[date] = Query(None, description="Optional end date"),
        service: ShiftService = Depends(get_service),
):
    """
    Return all shifts between start_date and end_date (default = start_date + 6 days).
    """
    shifts = service.get_weekly_shifts(start_date, end_date)

    return shifts


@router.get("/{shift_id}", response_model=ShiftRead)
def get_shift(shift_id: int, service: ShiftService = Depends(get_service)):
    shift = service.get_shift(shift_id)
    if not shift:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shift not found",
        )
    return shift


@router.post("/", response_model=ShiftRead, status_code=status.HTTP_201_CREATED)
def create_shift(shift_in: ShiftCreate, service: ShiftService = Depends(get_service)):
    return service.create_shift(shift_in)


@router.put("/{shift_id}", response_model=ShiftRead)
def update_shift(
    shift_id: int,
    shift_in: ShiftUpdate,
    service: ShiftService = Depends(get_service),
):
    shift = service.update_shift(shift_id, shift_in)
    if not shift:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shift not found",
        )
    return shift


@router.delete("/{shift_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_shift(shift_id: int, service: ShiftService = Depends(get_service)):
    ok = service.delete_shift(shift_id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shift not found",
        )
    return
