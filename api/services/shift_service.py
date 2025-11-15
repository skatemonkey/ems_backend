from sqlalchemy.orm import Session
from api.repositories.shift_repo import ShiftRepository
from api.schemas.shift import ShiftCreate, ShiftUpdate


class ShiftService:
    def __init__(self, db: Session):
        self.repo = ShiftRepository(db)

    def list_shifts(self):
        return self.repo.get_all()

    def get_shift(self, shift_id: int):
        return self.repo.get_by_id(shift_id)

    def create_shift(self, shift_in: ShiftCreate):
        return self.repo.create(shift_in)

    def update_shift(self, shift_id: int, shift_in: ShiftUpdate):
        return self.repo.update(shift_id, shift_in)

    def delete_shift(self, shift_id: int):
        return self.repo.delete(shift_id)
