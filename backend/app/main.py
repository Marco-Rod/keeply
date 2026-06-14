# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Configuración de CORS (Esencial para conectar con React a futuro)
# Por ahora permitimos localhost para desarrollo
origins = [
    "http://localhost:3000",  # Puerto típico de React
    "http://localhost:5173",  # Puerto típico de Vite
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": f"Bienvenido a la API de {settings.PROJECT_NAME}"}