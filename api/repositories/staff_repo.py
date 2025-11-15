from sqlalchemy.orm import Session
from api.models.staff import Staff
from api.schemas.staff import StaffCreate, StaffUpdate


class StaffRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Staff).all()

    def get_by_id(self, staff_id: int):
        return self.db.query(Staff).filter(Staff.id == staff_id).first()

    def create(self, staff_in: StaffCreate):
        staff = Staff(
            name=staff_in.name,
            age=staff_in.age,
            role=staff_in.role,
        )
        self.db.add(staff)
        self.db.commit()
        self.db.refresh(staff)
        return staff

    def update(self, staff_id: int, staff_in: StaffUpdate):
        staff = self.get_by_id(staff_id)
        if not staff:
            return None
        staff.name = staff_in.name
        staff.age = staff_in.age
        staff.role = staff_in.role
        self.db.commit()
        self.db.refresh(staff)
        return staff

    def delete(self, staff_id: int):
        staff = self.get_by_id(staff_id)
        if not staff:
            return False
        self.db.delete(staff)
        self.db.commit()
        return True
