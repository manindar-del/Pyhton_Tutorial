from fastapi import APIRouter, Depends, status
from app import service
from app.auth import verify_token
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import EmployeeCreate, EmployeeDeleteResponse, EmployeeRequest, EmployeeResponse, LoginRequest, LoginResponse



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

def get_employee_id(employee_id:int,db:Session = Depends(get_db)):
     return service.get_by_id(db, employee_id)
    
 
@auth_router.post("/login", response_model=LoginResponse)

def login(request:LoginRequest,db:Session = Depends(get_db)):
     return service.login(db, request.username, request.password)


# Employee Created

@router.post("", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(request:EmployeeCreate,db:Session = Depends(get_db)):
     return service.create_employee(db,request)


# Employee update

@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id, request:EmployeeRequest, db:Session = Depends(get_db)):
     return service.update_employee(db, employee_id, request)
     
# Delete Employee

@router.delete("/{employee_id}", response_model=EmployeeDeleteResponse, status_code=status.HTTP_200_OK)
def delete_employee(employee_id:int, db:Session = Depends(get_db)):
     return service.delete_employee(db,employee_id)