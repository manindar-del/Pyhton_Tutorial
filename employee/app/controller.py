from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import EmployeeResponse
from app import service


router = APIRouter(
    prefix="/api/employee",
    tags=["Employee"]
)

@router.get("", response_model=list[EmployeeResponse])

def get_employee(db:Session = Depends(get_db)):
    return service.get_all(db)

@router.get("/{employee_id}", response_model=EmployeeResponse)

def get_employee_id(employee_id:int, db:Session = Depends(get_db)):
    return service.get_by_id(db, employee_id)


    