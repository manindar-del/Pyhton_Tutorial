from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import Login, Employee

def find_all(db:Session):
    return db.scalars(select(Employee)).all()

def find_by_id(db: Session, employee_id: int):
    return db.query(Employee).filter(
        Employee.id == employee_id
    ).first()



def find_by_username(db:Session, username:str):
     return db.query(Login).filter(Login.username == username).first()

def find_by_email(db:Session, email:str):
    return db.query(Employee).filter(Employee.email == email).first()


def save(db:Session, employee:Employee):
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


def delete(db:Session, employee:Employee):
    db.delete(employee)
    db.commit()


