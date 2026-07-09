
from fastapi import FastAPI

app = FastAPI(
    title="Employee Management API",
    version="1.0.0",
    description="FastAPI Learning Project"
)

@app.get("/")
def home():
    return {
        "message": "Welcome Ashish!",
        "course": "30 Days FastAPI Challenge"
    }

@app.get("/health")
def health():
    return {
        "status": "UP"
    }

@app.get("/employees")
def employees():
    return [
        {
            "id": 1,
            "name": "Ashish Mondal",
            "role": "DevOps Engineer"
        },
        {
            "id": 2,
            "name": "Rahul",
            "role": "Python Developer"
        }
    ]
