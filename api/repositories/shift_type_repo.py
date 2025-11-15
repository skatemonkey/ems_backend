from sqlalchemy.orm import Session
from api.models.shift_type import ShiftType
from api.schemas.shift_type import ShiftTypeCreate, ShiftTypeUpdate


class ShiftTypeRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(ShiftType).all()

    def get_by_id(self, shift_type_id: int):
        return self.db.query(ShiftType).filter(ShiftType.id == shift_type_id).first()

    def create(self, st_in: ShiftTypeCreate):
        st = ShiftType(
            name=st_in.name,
            description=st_in.description,
        )
        self.db.add(st)
        self.db.commit()
        self.db.refresh(st)
        return st

    def update(self, shift_type_id: int, st_in: ShiftTypeUpdate):
        st = self.get_by_id(shift_type_id)
        if not st:
            return None
        st.name = st_in.name
        st.description = st_in.description
        self.db.commit()
        self.db.refresh(st)
        return st

    def delete(self, shift_type_id: int):
        st = self.get_by_id(shift_type_id)
        if not st:
            return False
        self.db.delete(st)
        self.db.commit()
        return True
