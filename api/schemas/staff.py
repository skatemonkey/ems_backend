from pydantic import BaseModel


class StaffBase(BaseModel):
    name: str
    age: int
    role: str


class StaffCreate(StaffBase):
    pass


class StaffUpdate(StaffBase):
    pass


class StaffRead(StaffBase):
    id: int

    class Config:
        orm_mode = True
