from pydantic import BaseModel, ConfigDict

class EmployeeResponse(BaseModel):
    id:int
    name:str
    email:str
    department:str
    
    model_config = ConfigDict(from_attributes=True)


class EmployeeCreate(BaseModel):
    name:str
    email:str
    department:str

    model_config = ConfigDict(from_attributes=True)


class EmployeeRequest(BaseModel):
    name:str
    email:str
    department:str
    model_config = ConfigDict(from_attributes=True)

class EmployeeDeleteResponse(BaseModel):
    message: str
    employee_id: int
class LoginRequest(BaseModel):
    username:str
    password:str

class LoginResponse(BaseModel):
    access_token:str
    token_type:str="bearer"

    model_config = ConfigDict(from_attributes=True)

