"""Pruebas de integración para autenticación y acceso a eventos."""

import hashlib

from src.enums import EstadoActivo
from src.inicializacion.extenciones import db
from src.schemas.persona_academica import PersonaAcademica


def test_login_exitoso_setea_cookies_y_hx_redirect(client, app):
    """Login válido responde 200, setea cookies JWT y Hx-Redirect."""

    response = client.post(
        "/startevent/autenticacion/login",
        data={"correo": "alejandra.andrade@uacm.edu.mx", "password": "123"},
    )

    assert response.status_code == 200
    assert response.headers["Hx-Redirect"] == "/startevent/eventos/"

    # Verificar cookies inspeccionando TODOS los headers Set-Cookie
    set_cookies = response.headers.getlist("Set-Cookie")
    assert any("access_token_cookie" in c for c in set_cookies)
    assert any("refresh_token_cookie" in c for c in set_cookies)


def test_login_credenciales_invalidas_muestra_error(client, app):
    """Login con password incorrecta devuelve HTML de notificación de error."""

    response = client.post(
        "/startevent/autenticacion/login",
        data={"correo": "alejandra.andrade@uacm.edu.mx", "password": "1234"},
    )
    assert response.status_code == 200
    assert "Hx-Redirect" not in response.headers
    assert "Correo o contraseña inválidos" in response.get_data(as_text=True)


def test_eventos_sin_login_rechaza(client):
    """GET /startevent/eventos/ sin cookies JWT responde 401."""
    response = client.get("/startevent/eventos/")
    assert response.status_code == 401


def test_flujo_login_y_acceso_a_eventos(client, app):
    """Tras login válido, el client autenticado accede a /eventos/."""

    login_response = client.post(
        "/startevent/autenticacion/login",
        data={"correo": "alejandra.andrade@uacm.edu.mx", "password": "123"},
    )
    assert login_response.status_code == 200

    eventos_response = client.get("/startevent/eventos/")
    assert eventos_response.status_code == 200
    assert eventos_response.content_type.startswith("text/html")