from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from api.database import get_db
from api.schemas.staff import StaffCreate, StaffUpdate, StaffRead
from api.services.staff_service import StaffService

router = APIRouter(prefix="/staff", tags=["Staff"])


def get_service(db: Session = Depends(get_db)) -> StaffService:
    return StaffService(db)


@router.get("/", response_model=List[StaffRead])
def list_staff(service: StaffService = Depends(get_service)):
    return service.list_staff()


@router.get("/{staff_id}", response_model=StaffRead)
def get_staff(staff_id: int, service: StaffService = Depends(get_service)):
    staff = service.get_staff(staff_id)
    if not staff:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff not found",
        )
    return staff


@router.post("/", response_model=StaffRead, status_code=status.HTTP_201_CREATED)
def create_staff(staff_in: StaffCreate, service: StaffService = Depends(get_service)):
    return service.create_staff(staff_in)


@router.put("/{staff_id}", response_model=StaffRead)
def update_staff(
    staff_id: int,
    staff_in: StaffUpdate,
    service: StaffService = Depends(get_service),
):
    staff = service.update_staff(staff_id, staff_in)
    if not staff:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff not found",
        )
    return staff


@router.delete("/{staff_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_staff(staff_id: int, service: StaffService = Depends(get_service)):
    ok = service.delete_staff(staff_id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff not found",
        )
    return
