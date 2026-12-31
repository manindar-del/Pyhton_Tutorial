from sqlalchemy.orm import Session
from app import repository
from fastapi import HTTPException, status
from app.auth import verify_password, create_access_token
from app.models import Employee, Login


def get_all(db:Session):
    return repository.find_all(db)

def get_by_id(db:Session, employee_id:int):
    employee  = repository.find_by_id(db, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )
    

def login(db:Session, username:str, password:str):
    user = db.query(Login).filter(
        Login.username == username
    ).first()

    if not user or  not verify_password(password,user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    access_token = create_access_token(user.username)
    return{
        "access_token": access_token,
        "token_type":"bearer"
    }


# Employee create

def create_employee(db:Session, request:Employee):
    exists_employee_email = repository.find_by_email(db,request.email)

    if exists_employee_email is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Employee is already created"
        )


    employee = Employee(
        name= request.name,
        email=request.email,
        department=request.department
         
     )
    repository.save(db, employee)
    return{
        "message":"Employee  successfully Add"
        }


def update_employee(db:Session, employee_id, request:Employee):
    exists_employee = repository.find_by_id(db, employee_id)

    if exists_employee is  None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    exists_employee_email = repository.find_by_email(db, request.email)
    if exists_employee_email is not None and exists_employee_email.id != employee_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail="Employee is already created"
        )


    exists_employee.name = request.name
    exists_employee.email = request.email
    exists_employee.department = request.department
    repository.save(db, exists_employee)

    return{
        "message":"Employee Details successfully update",
        "employee_id":employee_id
    }


def delete_employee(db:Session,employee_id:int):
    exists_employee = repository.find_by_id(db, employee_id)

    if exists_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="employee is not found"
        )
    repository.delete(db, exists_employee)
    return {
        "message":"Employee successfully deleted",
        "employee_id":employee_id
    }