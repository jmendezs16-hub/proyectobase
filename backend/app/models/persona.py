"""
Modelo de la tabla 'personas' en la base de datos.
Define las columnas y sus tipos de datos con SQLAlchemy.
"""
from sqlalchemy import Column, Integer, String, Date, DateTime
from sqlalchemy.sql import func
from app.database.database import Base

class Persona(Base):
    """
    Modelo que representa a una persona en el sistema.
    Atributos:
        id (int): Identificador unico autoincremental.
        nombre (str): Primer nombre de la persona.
        apellido (str): Apellido de la persona.
        email (str): Correo electronico unico.
        telefono (str): Numero de telefono (opcional).
        fecha_nacimiento (date): Fecha de nacimiento (opcional).
        creado_en (datetime): Timestamp de creacion automatico.
    """
    __tablename__ = "personas"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    telefono = Column(String(20), nullable=True)
    fecha_nacimiento = Column(Date, nullable=True)
    creado_en = Column(DateTime(timezone=True), server_default=func.now())