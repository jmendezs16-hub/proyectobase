"""
Punto de entrada principal de la aplicacion FastAPI.

Configura:
- La instancia de la aplicacion con metadatos
- CORS para permitir peticiones desde el frontend Vite
- Creacion automatica de tablas en la BD al iniciar
- Registro de todos los routers de la API
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import Base, engine
from app.routes import persona

# Crear tablas automaticamente al iniciar la aplicacion
# En produccion se recomienda usar Alembic para migraciones
Base.metadata.create_all(bind=engine)

# Instancia principal de FastAPI con metadatos para la documentacion
app = FastAPI(
    title="API de Personas",
    description="API RESTful para gestion de datos basicos de personas.",
    version="1.0.0",
    docs_url="/docs", # Swagger UI disponible en /docs
    redoc_url="/redoc", # ReDoc disponible en /redoc
)

# Configuracion de CORS
# Permite que el frontend (Vite en puerto 5173) consuma la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # En produccion: dominio real
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro de routers con prefijo de version
app.include_router(persona.router, prefix="/api/v1")

@app.get("/", tags=["Health"])
def health_check():
    """Endpoint de verificacion: confirma que la API esta funcionando."""
    return {"status": "ok", "mensaje": "API de Personas funcionando"}
