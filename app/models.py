"""Modelos de datos con Pydantic."""

from pydantic import BaseModel, Field


class TaskBase(BaseModel):
    """Modelo base de tarea."""

    title: str = Field(..., min_length=1, max_length=200, description="Título de la tarea")
    description: str | None = Field(None, max_length=1000, description="Descripción detallada")
    completed: bool = Field(False, description="Estado de completado")


class TaskCreate(TaskBase):
    """Modelo para crear una tarea."""

    pass


class TaskUpdate(BaseModel):
    """Modelo para actualizar una tarea."""

    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)
    completed: bool | None = None


class Task(TaskBase):
    """Modelo completo de tarea con ID."""

    id: int = Field(..., description="ID único de la tarea")

    class Config:
        """Configuración del modelo."""

        from_attributes = True
