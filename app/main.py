from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title = "Payflow API",
    description ="UPI Payment Simulator",
    version="1.0.0"
)

@app.get("/")
def home():
    return{
        "message": "Welcome to PayFlow",
        "status":"running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

class User(BaseModel):
    name: str
    email: str
    phone: str

@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "user": user
    }