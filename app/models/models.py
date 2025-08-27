# app/models/models.py
from typing import Optional
from sqlalchemy import Boolean, CHAR, DateTime, Integer, PrimaryKeyConstraint, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
import datetime

class Base(DeclarativeBase):
    pass

class Codigo(Base):
    __tablename__ = 'codigo'
    __table_args__ = (
        PrimaryKeyConstraint('id_codigo', name='codigo_pkey'),
    )

    id_codigo: Mapped[int] = mapped_column(Integer, primary_key=True)
    codigo: Mapped[str] = mapped_column(CHAR(6))
    bool_status: Mapped[bool] = mapped_column(Boolean)  # luego definimos el significado
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime)
    expired_at: Mapped[datetime.datetime] = mapped_column(DateTime)

class Usuario(Base):
    __tablename__ = 'usuario'
    __table_args__ = (
        PrimaryKeyConstraint('email', name='usuario_pkey'),
    )

    email: Mapped[str] = mapped_column(String(100), primary_key=True)
    cedula: Mapped[str] = mapped_column(CHAR(10))
    nombres: Mapped[str] = mapped_column(String(50))
    apellidos: Mapped[str] = mapped_column(String(50))
    celular: Mapped[str] = mapped_column(String(20))
    bool_status: Mapped[bool] = mapped_column(Boolean)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime)
    updated_at: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime)
    deleted_at: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime)
