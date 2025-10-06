"""Tests para los endpoints de la API."""

import os
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import init_db, DATABASE_URL

# Usar base de datos de prueba
TEST_DATABASE = "test_tasks.db"


@pytest.fixture(autouse=True)
def setup_test_db(monkeypatch):
    """Fixture para usar base de datos de prueba."""
    monkeypatch.setattr("app.database.DATABASE_URL", TEST_DATABASE)
    monkeypatch.setattr("app.crud.DATABASE_URL", TEST_DATABASE)

    # Limpiar y crear DB de prueba
    if os.path.exists(TEST_DATABASE):
        os.remove(TEST_DATABASE)

    init_db()
    yield

    # Limpiar después del test
    if os.path.exists(TEST_DATABASE):
        os.remove(TEST_DATABASE)


@pytest.fixture
def client():
    """Cliente de prueba de FastAPI."""
    return TestClient(app)


def test_root(client):
    """Test del endpoint raíz."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data


def test_health_check(client):
    """Test del health check."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


def test_create_task(client):
    """Test de creación de tarea."""
    task_data = {
        "title": "Test Task",
        "description": "Test Description",
        "completed": False,
    }

    response = client.post("/tasks", json=task_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] == task_data["description"]
    assert data["completed"] is False
    assert "id" in data


def test_create_task_minimal(client):
    """Test de creación de tarea con datos mínimos."""
    task_data = {"title": "Minimal Task"}

    response = client.post("/tasks", json=task_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["completed"] is False


def test_create_task_invalid(client):
    """Test de creación de tarea con datos inválidos."""
    # Sin título
    response = client.post("/tasks", json={"description": "No title"})
    assert response.status_code == 422

    # Título vacío
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422


def test_list_tasks_empty(client):
    """Test de listar tareas cuando no hay ninguna."""
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 0


def test_list_tasks(client):
    """Test de listar tareas."""
    # Crear algunas tareas
    for i in range(3):
        client.post("/tasks", json={"title": f"Task {i}"})

    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3


def test_list_tasks_pagination(client):
    """Test de paginación."""
    # Crear 5 tareas
    for i in range(5):
        client.post("/tasks", json={"title": f"Task {i}"})

    # Obtener primeras 2
    response = client.get("/tasks?skip=0&limit=2")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    # Obtener siguientes 2
    response = client.get("/tasks?skip=2&limit=2")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_list_tasks_limit_exceeded(client):
    """Test de límite máximo excedido."""
    response = client.get("/tasks?limit=1001")
    assert response.status_code == 400


def test_get_task(client):
    """Test de obtener tarea por ID."""
    # Crear tarea
    create_response = client.post("/tasks", json={"title": "Get Test"})
    task_id = create_response.json()["id"]

    # Obtener tarea
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Get Test"


def test_get_task_not_found(client):
    """Test de obtener tarea inexistente."""
    response = client.get("/tasks/999")
    assert response.status_code == 404


def test_update_task(client):
    """Test de actualizar tarea."""
    # Crear tarea
    create_response = client.post("/tasks", json={"title": "Original"})
    task_id = create_response.json()["id"]

    # Actualizar
    update_data = {
        "title": "Updated",
        "description": "New description",
        "completed": True,
    }
    response = client.put(f"/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated"
    assert data["description"] == "New description"
    assert data["completed"] is True


def test_update_task_partial(client):
    """Test de actualización parcial."""
    # Crear tarea
    create_response = client.post(
        "/tasks", json={"title": "Original", "description": "Original desc"}
    )
    task_id = create_response.json()["id"]

    # Actualizar solo completed
    response = client.put(f"/tasks/{task_id}", json={"completed": True})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Original"  # No cambia
    assert data["completed"] is True  # Cambia


def test_update_task_not_found(client):
    """Test de actualizar tarea inexistente."""
    response = client.put("/tasks/999", json={"title": "Updated"})
    assert response.status_code == 404


def test_delete_task(client):
    """Test de eliminar tarea."""
    # Crear tarea
    create_response = client.post("/tasks", json={"title": "To Delete"})
    task_id = create_response.json()["id"]

    # Eliminar
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    # Verificar que no existe
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404


def test_delete_task_not_found(client):
    """Test de eliminar tarea inexistente."""
    response = client.delete("/tasks/999")
    assert response.status_code == 404


def test_full_crud_cycle(client):
    """Test completo de ciclo CRUD."""
    # CREATE
    create_response = client.post(
        "/tasks", json={"title": "CRUD Test", "description": "Testing full cycle"}
    )
    assert create_response.status_code == 201
    task = create_response.json()
    task_id = task["id"]

    # READ
    read_response = client.get(f"/tasks/{task_id}")
    assert read_response.status_code == 200
    assert read_response.json()["title"] == "CRUD Test"

    # UPDATE
    update_response = client.put(f"/tasks/{task_id}", json={"completed": True})
    assert update_response.status_code == 200
    assert update_response.json()["completed"] is True

    # DELETE
    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 204

    # VERIFY DELETED
    final_response = client.get(f"/tasks/{task_id}")
    assert final_response.status_code == 404
