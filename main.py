
from fastapi import FastAPI
from app.calculator import add, subtract, multiply, divide

app = FastAPI(title="Calculator API")


@app.get("/")
def home():
    return {"message": "Calculator API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/add")
def addition(a: float, b: float):
    return {
        "operation": "addition",
        "result": add(a, b)
    }


@app.get("/subtract")
def subtraction(a: float, b: float):
    return {
        "operation": "subtraction",
        "result": subtract(a, b)
    }


@app.get("/multiply")
def multiplication(a: float, b: float):
    return {
        "operation": "multiplication",
        "result": multiply(a, b)
    }


@app.get("/divide")
def division(a: float, b: float):
    return {
        "operation": "division",
        "result": divide(a, b)
    }
