"""Fixtures para las pruebas de integración."""

import os
from typing import Generator

import pytest
from flask import Flask
from flask.testing import FlaskClient
from sqlalchemy.orm import scoped_session, sessionmaker
from werkzeug.test import TestResponse

from src import crear_app
from src.inicializacion.extenciones import db

# Forzar el entorno de pruebas ANTES de crear la app.
os.environ["FLASK_ENV"] = "Testing"


@pytest.fixture
def app() -> Generator:
    """Crea una instancia de la aplicación Flask para pruebas."""
    app = crear_app()
    with app.app_context():
        yield app


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """Crea un cliente de prueba para la aplicación Flask."""
    #
    return app.test_client()


@pytest.fixture
def db_session() -> Generator:
    """Sustituye la sesión de SQLAlchemy por otra diferente para pruebas."""
    connection = db.engine.connect()
    transaction = connection.begin()

    session_factory = sessionmaker(bind=connection)
    session = scoped_session(session_factory)

    original_session = db.session
    db.session = session  # pyright: ignore[reportAttributeAccessIssue]

    yield db.session

    db.session.remove()
    transaction.rollback()
    connection.close()
    db.session = original_session


def _login(client: FlaskClient, correo: str, password: str) -> TestResponse:
    """Hace login y devuelve la response (falla el test si no es 200."""
    return client.post(
        "/startevent/autenticacion/login",
        data={"correo": correo, "password": password},
    )


@pytest.fixture
def admin_client(app: Flask) -> FlaskClient:
    """Cliente ya autenticado como administrador."""
    client = app.test_client()
    resp = _login(client, "a@g", "123")
    assert resp.status_code == 200, resp.get_data(as_text=True)
    return client


@pytest.fixture
def organizador_client(app: Flask) -> FlaskClient:
    """Cliente ya autenticado como organizador."""
    client = app.test_client()
    resp = _login(client, "adolfo.escalona@uacm.edu.mx", "123")
    assert resp.status_code == 200, resp.get_data(as_text=True)
    return client
