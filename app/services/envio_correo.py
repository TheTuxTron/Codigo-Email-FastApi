# app/services/envio_correo.py
import os
from dotenv import load_dotenv
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from pydantic import EmailStr

load_dotenv()

# Configuración de conexión
conf = ConnectionConfig(
    MAIL_USERNAME=os.getenv("SMTP_USER"),
    MAIL_PASSWORD=os.getenv("SMTP_PASS"),
    MAIL_FROM=os.getenv("FROM_EMAIL"),
    MAIL_PORT=int(os.getenv("SMTP_PORT", 587)),
    MAIL_SERVER=os.getenv("SMTP_HOST"),
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,   
    USE_CREDENTIALS=True
)

# Función para enviar correo
async def enviar_codigo_email(destinatario: str, codigo: str) -> bool:
    try:
        cuerpo = f"""
        Hola 👋,

        Tu código de verificación es: {codigo}

        Este código expira en 5 minutos.

        ¡Gracias!
        """

        mensaje = MessageSchema(
            subject="Tu código de verificación",
            recipients=[destinatario],  # lista obligatoria
            body=cuerpo,
            subtype="plain"
        )

        fm = FastMail(conf)
        await fm.send_message(mensaje)  # ahora es async
        return True
    except Exception as e:
        print(f"Error enviando correo: {e}")
        return False
