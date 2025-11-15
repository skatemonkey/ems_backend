from datetime import date, datetime
from pydantic import BaseModel


class ShiftBase(BaseModel):
    staff_id: int
    date: date
    shift_type_id: int   # FK, not string


class ShiftCreate(ShiftBase):
    pass


class ShiftUpdate(ShiftBase):
    pass


class ShiftRead(ShiftBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
