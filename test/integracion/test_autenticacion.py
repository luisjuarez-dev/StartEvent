"""Pruebas de integración para autenticación y acceso a eventos."""

from flask.testing import FlaskClient
from sqlalchemy import text

from src.inicializacion.extenciones import db


def test_login_exitoso_setea_cookies_y_hx_redirect(
    client: FlaskClient,
) -> None:
    """Login válido responde 200, setea cookies JWT y Hx-Redirect."""
    response = client.post(
        "/startevent/autenticacion/login",
        data={"correo": "alejandra.andrade@uacm.edu.mx", "password": "123"},
    )
    print("Status:", response.status_code)
    print("Headers:", dict(response.headers))
    print("Hx-Redirect:", repr(response.headers.get("Hx-Redirect")))
    print("Body:", response.get_data(as_text=True)[:500])
    assert response.status_code == 200
    assert response.headers["Hx-Redirect"] == "/startevent/eventos/"

    # Verificar cookies inspeccionando TODOS los headers Set-Cookie
    set_cookies = response.headers.getlist("Set-Cookie")
    assert any("access_token_cookie" in c for c in set_cookies)
    assert any("refresh_token_cookie" in c for c in set_cookies)


def test_login_credenciales_invalidas_muestra_error(
    client: FlaskClient,
) -> None:
    """Login con password incorrecta devuelve HTML de notificación de error."""
    response = client.post(
        "/startevent/autenticacion/login",
        data={"correo": "alejandra.andrade@uacm.edu.mx", "password": "1234"},
    )
    assert response.status_code == 200
    assert "Hx-Redirect" not in response.headers
    assert "Correo o contraseña inválidos" in response.get_data(as_text=True)


def test_eventos_sin_login_rechaza(client: FlaskClient) -> None:
    """GET /startevent/eventos/ sin cookies JWT responde 401."""
    response = client.get("/startevent/eventos/")
    assert response.status_code == 401


def test_flujo_login_y_acceso_a_eventos(client: FlaskClient) -> None:
    """Tras login válido, el client autenticado accede a /eventos/."""
    login_response = client.post(
        "/startevent/autenticacion/login",
        data={"correo": "alejandra.andrade@uacm.edu.mx", "password": "123"},
    )

    assert login_response.status_code == 200
    eventos_response = client.get("/startevent/eventos/")
    assert eventos_response.status_code == 200
    assert eventos_response.content_type.startswith("text/html")


""" Ejemplo de como hacer una insercion a la BD de prueba.
def test_insert_tema(app, db_session):
    tema_evento = TemaEvento()
    tema_evento.id_evento_academico = 1
    tema_evento.tema = "Tema de prueba"
    db.session.add(tema_evento)
    db.session.commit()
"""

"""
def test_admin_ve_eventos(admin_client):
    r = admin_client.get("/startevent/eventos/")
    assert r.status_code == 200
    assert r.content_type.startswith("text/html")
    # y aquí compruebas que aparece el botón/form de "crear evento"
    assert b'<p class="font-bold text-gray-800">Nuevo evento</p>' in r.data
"""
