from sqlalchemy.orm import Session
from api.models.shift import Shift
from api.schemas.shift import ShiftCreate, ShiftUpdate


class ShiftRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Shift).all()

    def get_by_id(self, shift_id: int):
        return self.db.query(Shift).filter(Shift.id == shift_id).first()

    def create(self, shift_in: ShiftCreate):
        shift = Shift(
            staff_id=shift_in.staff_id,
            date=shift_in.date,
            shift_type_id=shift_in.shift_type_id,
        )
        self.db.add(shift)
        self.db.commit()
        self.db.refresh(shift)
        return shift

    def update(self, shift_id: int, shift_in: ShiftUpdate):
        shift = self.get_by_id(shift_id)
        if not shift:
            return None
        shift.staff_id = shift_in.staff_id
        shift.date = shift_in.date
        shift.shift_type_id = shift_in.shift_type_id
        self.db.commit()
        self.db.refresh(shift)
        return shift

    def delete(self, shift_id: int):
        shift = self.get_by_id(shift_id)
        if not shift:
            return False
        self.db.delete(shift)
        self.db.commit()
        return True

    def get_between_dates(self, start_date, end_date):
        return (
            self.db.query(Shift)
            .filter(Shift.date >= start_date)
            .filter(Shift.date <= end_date)
            .all()
        )
