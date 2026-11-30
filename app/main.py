from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Employee Management API")

# Dummy in-memory data. Data resets whenever the app restarts.
employees = [
    {"id": 1, "name": "Rahul", "department": "IT", "salary": 50000},
    {"id": 2, "name": "Priya", "department": "HR", "salary": 45000},
    {"id": 3, "name": "Arjun", "department": "Finance", "salary": 60000},
]


class EmployeeCreate(BaseModel):
    name: str
    department: str
    salary: float


@app.get("/")
def root():
    return {"message": "Employee API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/employees")
def get_employees():
    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee
    raise HTTPException(status_code=404, detail="Employee not found")


@app.post("/employees", status_code=201)
def create_employee(employee: EmployeeCreate):
    new_id = max((emp["id"] for emp in employees), default=0) + 1
    new_employee = {
        "id": new_id,
        "name": employee.name,
        "department": employee.department,
        "salary": employee.salary,
    }
    employees.append(new_employee)
    return new_employee


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    for index, employee in enumerate(employees):
        if employee["id"] == employee_id:
            employees.pop(index)
            return {"message": "Employee deleted successfully"}
    raise HTTPException(status_code=404, detail="Employee not found")
