from sqlalchemy.orm import Session

from api.repositories.shift_type_repo import ShiftTypeRepository
from api.schemas.shift_type import ShiftTypeCreate, ShiftTypeUpdate


class ShiftTypeService:
    def __init__(self, db: Session):
        self.repo = ShiftTypeRepository(db)

    def list_shift_types(self):
        return self.repo.get_all()

    def get_shift_type(self, shift_type_id: int):
        return self.repo.get_by_id(shift_type_id)

    def create_shift_type(self, st_in: ShiftTypeCreate):
        return self.repo.create(st_in)

    def update_shift_type(self, shift_type_id: int, st_in: ShiftTypeUpdate):
        return self.repo.update(shift_type_id, st_in)

    def delete_shift_type(self, shift_type_id: int):
        return self.repo.delete(shift_type_id)
