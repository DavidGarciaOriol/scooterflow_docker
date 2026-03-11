from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_crear_zona():
    respuesta = client.post(
        "/zonas",
        json={
            "nombre": "Centro",
            "codigo_postal": "41001",
            "limite_velocidad": 20
        }
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["nombre"] == "Centro"
    assert datos["codigo_postal"] == "41001"

def test_crear_patinete_vinculado_zona():

    zona = client.post(
        "/zonas",
        json={
            "nombre": "Norte",
            "codigo_postal": "41002",
            "limite_velocidad": 25
        }
    ).json()

    respuesta = client.post(
        "/patinetes",
        json={
            "numero_serie": "TEST-001",
            "modelo": "Ninebot",
            "bateria": 80,
            "estado": "disponible",
            "zona_id": zona["id"]
        }
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["zona_id"] == zona["id"]

def test_validacion_bateria():

    zona = client.post(
        "/zonas",
        json={
            "nombre": "Sur",
            "codigo_postal": "41003",
            "limite_velocidad": 20
        }
    ).json()

    respuesta = client.post(
        "/patinetes",
        json={
            "numero_serie": "TEST-002",
            "modelo": "Xiaomi",
            "bateria": 150,
            "estado": "disponible",
            "zona_id": zona["id"]
        }
    )

    assert respuesta.status_code == 422

def test_pasar_a_mantenimiento():

    zona = client.post(
        "/zonas",
        json={
            "nombre": "Este",
            "codigo_postal": "41004",
            "limite_velocidad": 20
        }
    ).json()

    client.post(
        "/patinetes",
        json={
            "numero_serie": "TEST-003",
            "modelo": "Xiaomi",
            "bateria": 10,
            "estado": "disponible",
            "zona_id": zona["id"]
        }
    )

    respuesta = client.post(f"/zonas/{zona['id']}/mantenimiento")

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["patinetes_actualizados"] == 1

def test_crear_patinete():

    zona = client.post(
        "/zonas",
        json={
            "nombre": "Oeste",
            "codigo_postal": "41005",
            "limite_velocidad": 25
        }
    ).json()

    respuesta = client.post(
        "/patinetes",
        json={
            "numero_serie": "TEST-004",
            "modelo": "Segway",
            "bateria": 60,
            "estado": "disponible",
            "zona_id": zona["id"]
        }
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["modelo"] == "Segway"


