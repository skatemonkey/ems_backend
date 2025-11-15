from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from api.database import Base


class ShiftType(Base):
    __tablename__ = "shift_types"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(String(200), nullable=True)

    # Relationship to shifts
    shifts = relationship("Shift", back_populates="shift_type_obj")
