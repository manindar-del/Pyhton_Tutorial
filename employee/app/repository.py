from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Employee

def find_all(db:Session):
    return db.scalars(select(Employee)).all()

def find_by_id(db:Session, employee_id:int):
    return db.get(Employee, employee_id)