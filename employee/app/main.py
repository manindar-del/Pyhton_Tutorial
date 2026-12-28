from fastapi import FastAPI
from app.controller import router, auth_router

app = FastAPI(
    title="Employee Management API",
    version="1.0"
)

app.include_router(auth_router)
app.include_router(router)


@app.get("/")
def home():
    return {
        "status": "SUCCESS",
        "message": "Employee API is running successfully"
    }

