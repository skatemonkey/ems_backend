from sqlalchemy.orm import Session

from api.repositories.staff_repo import StaffRepository
from api.schemas.staff import StaffCreate, StaffUpdate


class StaffService:
    def __init__(self, db: Session):
        self.repo = StaffRepository(db)

    def list_staff(self):
        return self.repo.get_all()

    def get_staff(self, staff_id: int):
        return self.repo.get_by_id(staff_id)

    def create_staff(self, staff_in: StaffCreate):
        return self.repo.create(staff_in)

    def update_staff(self, staff_id: int, staff_in: StaffUpdate):
        return self.repo.update(staff_id, staff_in)

    def delete_staff(self, staff_id: int):
        return self.repo.delete(staff_id)
