"""API REST de Tareas con FastAPI - Proyecto ejemplo Taller IA y Agentes."""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app import __version__
from app.crud import create_task, delete_task, get_task, get_tasks, update_task
from app.database import init_db
from app.models import Task, TaskCreate, TaskUpdate

# Inicializar base de datos
init_db()

# Crear aplicación FastAPI
app = FastAPI(
    title="API de Tareas",
    description="API REST de ejemplo para el taller de IA y Agentes - Hackerspace Valencia",
    version=__version__,
    contact={
        "name": "Ignacio L. D.",
        "url": "https://ignacio.tech",
    },
)

# Configurar CORS para permitir requests desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",  # Alternative dev server
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["info"])
async def root() -> dict[str, str]:
    """
    Endpoint raíz de la API.

    Returns:
        dict: Información básica de la API
    """
    return {
        "message": "API de Tareas - Taller IA y Agentes",
        "version": __version__,
        "docs": "/docs",
    }


@app.get("/tasks", response_model=list[Task], tags=["tasks"])
async def list_tasks(skip: int = 0, limit: int = 100) -> list[Task]:
    """
    Lista todas las tareas con paginación.

    Args:
        skip: Número de registros a saltar (default: 0)
        limit: Número máximo de registros (default: 100, max: 1000)

    Returns:
        list[Task]: Lista de tareas
    """
    if limit > 1000:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Limit cannot exceed 1000",
        )

    return get_tasks(skip=skip, limit=limit)


@app.get("/tasks/{task_id}", response_model=Task, tags=["tasks"])
async def read_task(task_id: int) -> Task:
    """
    Obtiene una tarea por su ID.

    Args:
        task_id: ID de la tarea

    Returns:
        Task: Tarea encontrada

    Raises:
        HTTPException: Si la tarea no existe (404)
    """
    task = get_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return task


@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["tasks"])
async def create_new_task(task: TaskCreate) -> Task:
    """
    Crea una nueva tarea.

    Args:
        task: Datos de la tarea a crear

    Returns:
        Task: Tarea creada con su ID
    """
    return create_task(task)


@app.put("/tasks/{task_id}", response_model=Task, tags=["tasks"])
async def update_existing_task(task_id: int, task_update: TaskUpdate) -> Task:
    """
    Actualiza una tarea existente.

    Args:
        task_id: ID de la tarea a actualizar
        task_update: Datos a actualizar

    Returns:
        Task: Tarea actualizada

    Raises:
        HTTPException: Si la tarea no existe (404)
    """
    updated_task = update_task(task_id, task_update)
    if updated_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return updated_task


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["tasks"])
async def delete_existing_task(task_id: int) -> None:
    """
    Elimina una tarea por su ID.

    Args:
        task_id: ID de la tarea a eliminar

    Raises:
        HTTPException: Si la tarea no existe (404)
    """
    deleted = delete_task(task_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )


@app.get("/health", tags=["info"])
async def health_check() -> JSONResponse:
    """
    Endpoint de health check.

    Returns:
        JSONResponse: Estado de la aplicación
    """
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"status": "healthy", "version": __version__},
    )
