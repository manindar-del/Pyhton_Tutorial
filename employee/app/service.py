
from http.client import HTTPException
from sqlalchemy.orm import Session
from app import repository


def get_all(db:Session):
    return repository.find_all(db)

def get_by_id(db:Session, employee_id:int):
    employee = repository.find_by_id(db, employee_id)


    if employee is None:
        raise HTTPException(
            status_code = 404,
            details="Employee is not found" 
        )