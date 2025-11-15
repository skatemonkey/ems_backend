from pydantic import BaseModel


class ShiftTypeBase(BaseModel):
    name: str
    description: str | None = None


class ShiftTypeCreate(ShiftTypeBase):
    pass


class ShiftTypeUpdate(BaseModel):
    name: str | None = None
    description: str | None = None


class ShiftTypeRead(ShiftTypeBase):
    id: int

    class Config:
        orm_mode = True
