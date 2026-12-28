
from sqlalchemy.orm import Session
from app import repository
from fastapi import HTTPException, status
from app.models import Login
from app.auth import verify_password, create_access_token

def get_all(db:Session):
    return repository.find_all(db)

def get_by_id(db:Session, employee_id:int):
    employee = repository.find_by_id(db, employee_id)


    if employee is None:
        raise HTTPException(
            status_code = 404,
            details="Employee is not found" 
        )

def login(db: Session, username: str, password: str):

    user = db.query(Login).filter(
        Login.username == username
    ).first()

    if not user or not verify_password(password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    access_token = create_access_token(user.username)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


