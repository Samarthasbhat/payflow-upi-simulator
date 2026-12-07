from fastapi import FastAPI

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
