from fastapi.testclient import TestClient

from src.gateway.main import app


client = TestClient(app)


def test_health_reports_gateway_status():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"servicio": "gateway", "estado": "ok"}


def test_unknown_route_uses_problem_details():
    response = client.get("/ruta-inexistente")

    assert response.status_code == 404
    assert response.headers["content-type"].startswith("application/problem+json")
    assert response.json() == {
        "type": "/errores/no-encontrado",
        "title": "No encontrado",
        "status": 404,
        "detail": "La ruta o el recurso no existe.",
        "instance": "/ruta-inexistente",
    }
