from app.web import create_app



def test_health_returns_ok():
    app = create_app()
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}



def test_create_order_returns_201_when_payload_is_valid():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/orders",
        json={
            "customer_id": "CUST-001",
            "items": [{"product_id": "P1", "quantity": 2}],
        },
    )

    data = response.get_json()
    assert response.status_code == 201
    assert data["message"] == "Commande créée"
    assert data["order"]["customer_id"] == "CUST-001"



def test_create_order_returns_400_when_customer_id_is_missing():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/orders",
        json={
            "items": [{"product_id": "P1", "quantity": 2}],
        },
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "customer_id manquant"
