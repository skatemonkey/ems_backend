from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from api.database import get_db
from api.schemas.shift_type import ShiftTypeCreate, ShiftTypeUpdate, ShiftTypeRead
from api.services.shift_type_service import ShiftTypeService

router = APIRouter(prefix="/shift-types", tags=["Shift Types"])


def get_service(db: Session = Depends(get_db)) -> ShiftTypeService:
    return ShiftTypeService(db)


@router.get("/", response_model=List[ShiftTypeRead])
def list_shift_types(service: ShiftTypeService = Depends(get_service)):
    return service.list_shift_types()


@router.get("/{shift_type_id}", response_model=ShiftTypeRead)
def get_shift_type(
    shift_type_id: int,
    service: ShiftTypeService = Depends(get_service),
):
    obj = service.get_shift_type(shift_type_id)
    if not obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shift type not found",
        )
    return obj


@router.post("/", response_model=ShiftTypeRead, status_code=status.HTTP_201_CREATED)
def create_shift_type(
    st_in: ShiftTypeCreate,
    service: ShiftTypeService = Depends(get_service),
):
    return service.create_shift_type(st_in)


@router.put("/{shift_type_id}", response_model=ShiftTypeRead)
def update_shift_type(
    shift_type_id: int,
    st_in: ShiftTypeUpdate,
    service: ShiftTypeService = Depends(get_service),
):
    obj = service.update_shift_type(shift_type_id, st_in)
    if not obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shift type not found",
        )
    return obj


@router.delete("/{shift_type_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_shift_type(
    shift_type_id: int,
    service: ShiftTypeService = Depends(get_service),
):
    ok = service.delete_shift_type(shift_type_id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shift type not found",
        )
    return
