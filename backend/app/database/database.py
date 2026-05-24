"""
Modulo de configuracion de la base de datos.
Gestiona la conexion con PostgreSQL usando SQLAlchemy.
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# URL de conexion tomada de variable de entorno
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://admin:secret@localhost:5432/mi_db"
)

# Motor de conexion a PostgreSQL
engine = create_engine(DATABASE_URL)

# Fabrica de sesiones: cada request obtiene su propia sesion
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Clase base de la que heredan todos los modelos
Base = declarative_base()

def get_db():
    """
    Generador de sesion de BD para inyeccion de dependencias.
    Cierra la sesion automaticamente al finalizar cada request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()