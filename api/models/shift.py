from datetime import datetime
from sqlalchemy import Column, Integer, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from api.database import Base


class Shift(Base):
    __tablename__ = "shifts"

    id = Column(Integer, primary_key=True, index=True)
    staff_id = Column(Integer, ForeignKey("staff.id"), nullable=False)
    date = Column(Date, nullable=False)

    # foreign key to ShiftType
    shift_type_id = Column(Integer, ForeignKey("shift_types.id"), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    staff = relationship("Staff", back_populates="shifts")
    shift_type_obj = relationship("ShiftType", back_populates="shifts")
