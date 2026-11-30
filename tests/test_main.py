import pytest
from fastapi.testclient import TestClient
from app.main import app, employees
client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_employees():
    """Restore dummy data before each test to keep tests independent."""
    original = [
        {"id": 1, "name": "Rahul", "department": "IT", "salary": 50000},
        {"id": 2, "name": "Priya", "department": "HR", "salary": 45000},
        {"id": 3, "name": "Arjun", "department": "Finance", "salary": 60000},
    ]
    employees.clear()
    employees.extend(original)
    yield
    employees.clear()
    employees.extend(original)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Employee API is running"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_get_employees():
    response = client.get("/employees")
    assert response.status_code == 200
    assert len(response.json()) == 3


def test_get_employee_by_id():
    response = client.get("/employees/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Rahul"


def test_employee_not_found():
    response = client.get("/employees/999")
    assert response.status_code == 404


def test_create_employee():
    response = client.post(
        "/employees",
        json={"name": "Test User", "department": "Engineering", "salary": 70000},
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Test User"
    assert response.json()["department"] == "Engineering"
    assert response.json()["id"] == 4


def test_delete_employee():
    response = client.delete("/employees/2")
    assert response.status_code == 200
    assert response.json()["message"] == "Employee deleted successfully"
    assert client.get("/employees/2").status_code == 404


def test_delete_nonexistent_employee():
    response = client.delete("/employees/999")
    assert response.status_code == 404
