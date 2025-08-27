# app/services/codigo_autenticacion.py
import datetime
from sqlalchemy.orm import Session
from random import randint
from app.models.models import Codigo, Usuario

def generar_codigo():
    """Genera un código de 6 dígitos"""
    return f"{randint(100000, 999999)}"

def guardar_codigo(db: Session, email: str, codigo: str):
    """
    Guarda un código asociado a un usuario en la BD.
    """
    usuario = db.query(Usuario).filter(Usuario.email == email).first()
    if not usuario:
        return False

    nuevo_codigo = Codigo(
        codigo=codigo,
        bool_status=True,
        created_at=datetime.datetime.now(),
        expired_at=datetime.datetime.now() + datetime.timedelta(minutes=5)
    )

    db.add(nuevo_codigo)
    db.commit()
    db.refresh(nuevo_codigo)
    return True

def validar_codigo(db: Session, email: str, codigo_input: str):
    """
    Valida si el código ingresado es correcto y no expiró.
    """
    codigo_obj = db.query(Codigo).filter(
        Codigo.codigo == codigo_input,
        Codigo.expired_at > datetime.datetime.now()
    ).first()

    if codigo_obj:
        # Activar código
        codigo_obj.bool_status = True
        usuario = db.query(Usuario).filter(Usuario.email == email).first()
        if usuario:
            usuario.bool_status = True
            db.commit()
            return True
    return False
