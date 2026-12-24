

from app.database import Base
from sqlalchemy import Column, String, Integer


class Employee(Base):

    __tablename__ ="employeeData"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    department = Column(String(100), nullable=False)

