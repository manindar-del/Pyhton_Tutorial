from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import EmployeeResponse, LoginRequest, LoginResponse
from app import service
from app.auth import verify_token

router = APIRouter(
    prefix="/api/employee",
    tags=["Employee"],
    dependencies=[Depends(verify_token)]
  
)

auth_router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"],
   
)
@router.get("", response_model=list[EmployeeResponse])

def get_employee(db:Session = Depends(get_db)):
    return service.get_all(db)

@router.get("/{employee_id}", response_model=EmployeeResponse)

def get_employee_id(employee_id:int, db:Session = Depends(get_db)):
    return service.get_by_id(db, employee_id)


@auth_router.post("/login", response_model=LoginResponse)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    # print("Login controller executed")

    return service.login(
        db,
        request.username,
        request.password
    )


