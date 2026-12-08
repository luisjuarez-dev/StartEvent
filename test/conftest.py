"""Fixtures para las pruebas de integración."""

import os
from pathlib import Path

import pytest
from flask import Flask
from flask.testing import FlaskClient
from sqlalchemy import text

from src import crear_app
from src.inicializacion.extenciones import db

# Forzar el entorno de pruebas ANTES de crear la app.
os.environ["FLASK_ENV"] = "Testing"
CAMBIAR_SI_DEBUG=False

@pytest.fixture
def app() -> Flask:
    """Crea una instancia de la aplicación Flask para pruebas."""
    app = crear_app()
    with app.app_context():
        archivo = Path.open(
            app.config["DIRECTORIO_BACKUP"] / "backup_prueba.sql",
            "r",
            encoding="utf-8",
        )
        sql = archivo.read()
        raw_conn = db.engine.raw_connection()
        try:
            raw_conn.executescript(sql)
            raw_conn.commit()
        finally:
            raw_conn.close()
        yield app



@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """Crea un cliente de prueba para la aplicación Flask."""
    return app.test_client()