"""Operaciones CRUD para tareas."""

import sqlite3
from typing import List

from app.database import get_db
from app.models import Task, TaskCreate, TaskUpdate


def create_task(task: TaskCreate) -> Task:
    """
    Crea una nueva tarea en la base de datos.

    Args:
        task: Datos de la tarea a crear

    Returns:
        Task: Tarea creada con su ID

    Raises:
        sqlite3.Error: Si hay error en la base de datos
    """
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tasks (title, description, completed) VALUES (?, ?, ?)",
            (task.title, task.description, int(task.completed)),
        )
        task_id = cursor.lastrowid

    return get_task(task_id)  # type: ignore


def get_task(task_id: int) -> Task | None:
    """
    Obtiene una tarea por su ID.

    Args:
        task_id: ID de la tarea

    Returns:
        Task | None: Tarea encontrada o None si no existe
    """
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        row = cursor.fetchone()

    if row is None:
        return None

    return Task(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        completed=bool(row["completed"]),
    )


def get_tasks(skip: int = 0, limit: int = 100) -> List[Task]:
    """
    Obtiene una lista de tareas con paginación.

    Args:
        skip: Número de registros a saltar
        limit: Número máximo de registros a devolver

    Returns:
        List[Task]: Lista de tareas
    """
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM tasks ORDER BY id DESC LIMIT ? OFFSET ?",
            (limit, skip),
        )
        rows = cursor.fetchall()

    return [
        Task(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            completed=bool(row["completed"]),
        )
        for row in rows
    ]


def update_task(task_id: int, task_update: TaskUpdate) -> Task | None:
    """
    Actualiza una tarea existente.

    Args:
        task_id: ID de la tarea a actualizar
        task_update: Datos a actualizar

    Returns:
        Task | None: Tarea actualizada o None si no existe
    """
    # Verificar que la tarea existe
    existing_task = get_task(task_id)
    if existing_task is None:
        return None

    # Preparar datos a actualizar (solo los campos no None)
    update_data = task_update.model_dump(exclude_unset=True)

    if not update_data:
        return existing_task

    # Construir query dinámicamente
    set_clauses = []
    values = []

    for field, value in update_data.items():
        set_clauses.append(f"{field} = ?")
        # Convertir bool a int para SQLite
        values.append(int(value) if isinstance(value, bool) else value)

    values.append(task_id)

    query = f"UPDATE tasks SET {', '.join(set_clauses)} WHERE id = ?"

    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute(query, tuple(values))

    return get_task(task_id)


def delete_task(task_id: int) -> bool:
    """
    Elimina una tarea por su ID.

    Args:
        task_id: ID de la tarea a eliminar

    Returns:
        bool: True si se eliminó, False si no existía
    """
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        deleted = cursor.rowcount > 0

    return deleted
