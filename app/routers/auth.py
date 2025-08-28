# app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.conexion import SessionLocal
from app.schemas.auth import EmailRequest, CodigoRequest
from app.services.codigo_autenticacion import generar_codigo, guardar_codigo, validar_codigo
from app.services.envio_correo import enviar_codigo_email

router = APIRouter(prefix="/auth", tags=["Autenticación"])

# Dependency para obtener sesión de DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/enviar-codigo")
async def enviar_codigo(data: EmailRequest, db: Session = Depends(get_db)):
    codigo = generar_codigo()
    if guardar_codigo(db, data.email, codigo):
        enviado = await enviar_codigo_email(data.email, codigo)  # 👈 await porque es async
        if enviado:
            return {"message": "Código enviado correctamente ✅"}
        raise HTTPException(status_code=500, detail="Error enviando el correo ❌")
    raise HTTPException(status_code=404, detail="Usuario no encontrado ❌")

@router.post("/validar-codigo")
def validar(data: CodigoRequest, db: Session = Depends(get_db)):
    if validar_codigo(db, data.email, data.codigo):
        return {"message": "Usuario autenticado y activado ✅"}
    raise HTTPException(status_code=400, detail="Código inválido o expirado ❌")
