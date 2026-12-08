"""Módulo de configuración de la aplicación StartEvent.

Define las clases de configuración para desarrollo, producción y testing
"""

import os
from datetime import timedelta
from pathlib import Path
from sqlalchemy.pool import StaticPool

from dotenv import load_dotenv

ARCHIVO_EJECUTANDODSE = Path(__file__).resolve()  # config.py

load_dotenv()


class Config:
    """Clase base de configuración con variables comunes.

    Attributes:
        SQLALCHEMY_DATABASE_URI (str): URI de conexión a PostgreSQL.
        JWT_SECRET_KEY (str): clave secreta para firmar tokens JWT.
        JWT_TOKEN_LOCATION (list): ubicaciones donde se buscan los tokens.
        JWT_ACCESS_TOKEN_EXPIRES (timedelta): tiempo de expiración del token
        de acceso.
        JWT_REFRESH_TOKEN_EXPIRES (timedelta): tiempo de expiración del token
        de refrescar.
        JWT_POR_EXPIRAR (timedelta): tiempo antes de que el token se considere
        próximo a expirar.
        DIRECTORIO_DOCUMENTOS (Path): ruta al directorio de documentos.
        DIRECTORIO_BACKUP (Path): ruta al directorio de backups.
        DIRECTORIO_TEMPLATES (Path): ruta al directorio de templates HTML.
        PIMIENTA (str): clave de encriptación adicional para hash de
        contraseñas.

    """

    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    JWT_TOKEN_LOCATION = ["cookies"]
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=2)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)
    JWT_POR_EXPIRAR = timedelta(minutes=30)
    DIRECTORIO_STARTEVENT = ARCHIVO_EJECUTANDODSE.parents[
        2
    ]  # 2 padres arriba de wsgi.py. "/StartEvent"
    DIRECTORIO_DOCUMENTOS = DIRECTORIO_STARTEVENT / "Documentos"
    DIRECTORIO_BACKUP = DIRECTORIO_STARTEVENT / "Backups"
    DIRECTORIO_TEMPLATES = DIRECTORIO_STARTEVENT / "src" / "templates"
    PIMIENTA = os.getenv("PIMIENTA")


class DevelopmentConfig(Config):
    """Clase de configuración para el desarrollo local.

    Attributes:
        DEBUG (bool): activa el modo debug de Flask.
        JWT_COOKIE_SECURE (bool): desactiva las cookies seguras por HTTP

    """

    DEBUG = True
    JWT_COOKIE_SECURE = False
    SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI_DESARROLLO")


class ProductionConfig(Config):
    """Clase de configuraciíon para el entorno de producción.

    Attributes:
        DEBUG (bool): desactiva el modo debug de Flask.
        JWT_COOKIE_SECURE (bool): activa las cookies seguras por HTTP

    """

    DEBUG = False
    JWT_COOKIE_SECURE = True
    SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI_PRODUCCION")



class TestingConfig(Config):
    """Clase de configuración para el entorno de pruebas.

    Attributes:
        DEBUG (bool): desactiva el modo debug de Flask.
        JWT_COOKIE_SECURE (bool): desactiva las cookies seguras por HTTP.
        TESTING (bool): activa el modo testing de Flask.
        SQLALCHEMY_DATABASE_URI (str): base de datos SQLite en memoria.
        SQLALCHEMY_TRACK_MODIFICATIONS (bool): silencia warnings de SQLAlchemy.
        SQLALCHEMY_ENGINE_OPTIONS (dict): pool estático para que :memory:
            comparta la misma conexión entre hilos.

    """

    DEBUG = False
    JWT_COOKIE_SECURE = False
    TESTING = True
    SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI_PRUEBA")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "poolclass": StaticPool,
        "connect_args": {"check_same_thread": False},
    }
