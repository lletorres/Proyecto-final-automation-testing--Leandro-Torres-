import requests
from utils.logger import logger


def test_obtener_usuario_exitoso(base_url, headers):
    """Escenario positivo (GET): consulta un usuario existente y valida
    código 200, cabeceras, estructura JSON, valores y tiempo de respuesta.
    """
    url = f"{base_url}/users/2"
    logger.info("Iniciando GET a %s", url)

    response = requests.get(url, headers=headers)

    # NIVEL 1: STATUS CODE (200 OK)
    assert response.status_code == 200

    # NIVEL 2: HEADERS (Confirmamos que la respuesta sea JSON)
    assert "application/json" in response.headers["Content-Type"]

    # NIVEL 3: ESTRUCTURA DEL JSON (Claves y tipos de datos esperados)
    body = response.json()
    assert isinstance(body, dict)
    assert "data" in body
    assert isinstance(body["data"], dict)

    for campo in ("id", "email", "first_name", "last_name"):
        assert campo in body["data"]

    # NIVEL 4: CONTENIDO (Validamos los datos puntuales del usuario 2)
    assert body["data"]["id"] == 2
    assert body["data"]["email"] == "janet.weaver@reqres.in"

    # NIVEL 5: RENDIMIENTO (Tiempo de respuesta menor a 3 segundos)
    assert response.elapsed.total_seconds() < 3
    logger.info("GET /users/2 validado correctamente en %.2fs", response.elapsed.total_seconds())


def test_obtener_usuario_inexistente(base_url, headers):
    """Escenario negativo (GET): consulta un ID inexistente y verifica
    que la API responda con estado 404 Not Found y cuerpo vacío.
    """
    url = f"{base_url}/users/999"
    logger.info("Iniciando GET negativo a %s", url)

    response = requests.get(url, headers=headers)

    # NIVEL 1: STATUS CODE (404 Not Found)
    assert response.status_code == 404

    # NIVEL 2: HEADERS
    assert "application/json" in response.headers["Content-Type"]

    # NIVEL 3 Y 4: ESTRUCTURA Y CONTENIDO (ReqRes devuelve un objeto JSON vacío {})
    assert response.json() == {}

    # NIVEL 5: RENDIMIENTO
    assert response.elapsed.total_seconds() < 3
    logger.info("Escenario negativo 404 validado correctamente")


def test_crear_usuario(base_url, headers):
    """Escenario positivo (POST): envía un payload JSON para dar de alta
    un nuevo usuario y valida estado 201 Created junto con el ID generado.
    """
    url = f"{base_url}/users"
    nuevo_usuario = {
        "email": "jose.montezuma@bue.edu.ar",
        "first_name": "Jose",
        "last_name": "Montezuma",
        "job": "Instructor",
    }
    logger.info("Iniciando POST a %s con payload: %s", url, nuevo_usuario)

    response = requests.post(url, headers=headers, json=nuevo_usuario)

    # NIVEL 1: STATUS CODE (201 Created)
    assert response.status_code == 201

    # NIVEL 2: HEADERS
    assert "application/json" in response.headers["Content-Type"]

    # NIVEL 3: ESTRUCTURA (Debe devolver los datos enviados + id y createdAt)
    body = response.json()
    for campo in ("id", "email", "first_name", "last_name", "createdAt"):
        assert campo in body

    # NIVEL 4: CONTENIDO (Comparamos lo devuelto contra lo enviado)
    assert body["email"] == nuevo_usuario["email"]
    assert body["first_name"] == nuevo_usuario["first_name"]
    assert body["last_name"] == nuevo_usuario["last_name"]

    # NIVEL 5: RENDIMIENTO
    assert response.elapsed.total_seconds() < 3
    logger.info("Usuario creado con ID %s", body["id"])


def test_eliminar_usuario(base_url, headers):
    """Escenario positivo (DELETE): elimina un usuario y verifica estado
    204 No Content sin cabecera Content-Type ni cuerpo de respuesta.
    """
    url = f"{base_url}/users/2"
    logger.info("Iniciando DELETE a %s", url)

    response = requests.delete(url, headers=headers)

    # NIVEL 1: STATUS CODE (204 No Content)
    assert response.status_code == 204

    # NIVEL 2: HEADERS (Una respuesta 204 no debe incluir Content-Type)
    assert "Content-Type" not in response.headers

    # NIVEL 3 Y 4: ESTRUCTURA Y CONTENIDO (El cuerpo debe estar completamente vacío)
    assert len(response.content) == 0

    # NIVEL 5: RENDIMIENTO
    assert response.elapsed.total_seconds() < 3
    logger.info("DELETE /users/2 validado correctamente")