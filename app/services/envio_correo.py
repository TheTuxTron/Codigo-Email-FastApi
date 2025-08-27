# app/services/envio_correo.py
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
FROM_EMAIL = os.getenv("FROM_EMAIL")

def enviar_codigo_email(destinatario: str, codigo: str) -> bool:
    try:
        # Crear mensaje
        mensaje = MIMEMultipart()
        mensaje["From"] = FROM_EMAIL
        mensaje["To"] = destinatario
        mensaje["Subject"] = "Tu código de verificación"

        cuerpo = f"""
        Hola 👋,

        Tu código de verificación es: {codigo}

        Este código expira en 5 minutos.

        ¡Gracias!
        """
        mensaje.attach(MIMEText(cuerpo, "plain"))

        # Conectar a servidor SMTP
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            server.sendmail(FROM_EMAIL, destinatario, mensaje.as_string())

        return True
    except Exception as e:
        print(f"Error enviando correo: {e}")
        return False
