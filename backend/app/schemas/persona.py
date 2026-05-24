"""
Esquemas Pydantic para el recurso Persona.
Definen las reglas de validacion para los datos de entrada y salida.
"""
from pydantic import BaseModel, EmailStr, Field
from datetime import date, datetime
from typing import Optional

class PersonaBase(BaseModel):
    """Campos comunes compartidos entre creacion y lectura."""
    nombre: str = Field(..., min_length=2, max_length=100)
    apellido: str = Field(..., min_length=2, max_length=100)
    email: EmailStr # Valida formato de email
    telefono: Optional[str] = Field(None, max_length=20)
    fecha_nacimiento: Optional[date] = None

class PersonaCreate(PersonaBase):
    """
    Esquema para crear una nueva persona (POST).
    Hereda todos los campos de PersonaBase.
    """
    pass

class PersonaUpdate(BaseModel):
    """
    Esquema para actualizar una persona (PUT/PATCH).
    Todos los campos son opcionales para actualizaciones parciales.
    """
    nombre: Optional[str] = Field(None, min_length=2,
    max_length=100)
    apellido: Optional[str] = Field(None, min_length=2,
    max_length=100)
    email: Optional[EmailStr] = None
    telefono: Optional[str] = None
    fecha_nacimiento: Optional[date] = None

class PersonaResponse(PersonaBase):
    """
    Esquema para la respuesta de la API (GET).
    Incluye id y creado_en generados por la BD.
    """
    id: int
    creado_en: datetime

class Config:
    from_attributes = True # Convierte modelos SQLAlchemy a Pydantic

