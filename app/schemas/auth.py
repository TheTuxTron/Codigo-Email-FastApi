# app/schemas/auth.py
from pydantic import BaseModel, EmailStr

class EmailRequest(BaseModel):
    email: EmailStr

class CodigoRequest(BaseModel):
    email: EmailStr
    codigo: str
