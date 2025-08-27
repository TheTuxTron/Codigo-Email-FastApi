# app/main.py
from fastapi import FastAPI
from app.database.conexion import engine
from app.models.models import Base
from app.routers import auth

app = FastAPI(title="API de Autenticación con Códigos")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

app.include_router(auth.router)

@app.get("/", tags=["Health"])
def health():
    return {"status": "ok"}
