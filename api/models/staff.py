from sqlalchemy import Column, Integer, String
from api.database import Base
from sqlalchemy.orm import relationship

class Staff(Base):
    __tablename__ = "staff"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    role = Column(String, nullable=False)

    shifts = relationship("Shift", back_populates="staff")
