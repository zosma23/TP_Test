import pytest
from app.web import create_app

@pytest.fixture
def client():
    app = create_app()
    return app.test_client()

# 1. Commande valide
def test_create_order_success(client):
    response = client.post("/orders", json={
        "customer_id": "CUST-001",
        "items": [{"product_id": "P1", "quantity": 1}]
    })
    assert response.status_code == 201
    assert response.get_json()["message"] == "Commande créée"

# 2. Champ manquant (ex: pas d'items)
def test_create_order_missing_field(client):
    response = client.post("/orders", json={"customer_id": "CUST-001"})
    assert response.status_code == 400
    assert "error" in response.get_json()

# 3. Quantité invalide (Panier vide)
def test_create_order_empty_items(client):
    response = client.post("/orders", json={
        "customer_id": "CUST-001",
        "items": [] # Liste vide
    })
    assert response.status_code == 400
    assert response.get_json()["error"] == "Le panier ne peut pas être vide"

# 4. JSON invalide (Syntaxe cassée)
def test_create_order_invalid_json(client):
    # On envoie une chaîne de caractères mal formée au lieu d'un dictionnaire
    response = client.post("/orders", 
                           data="c'est pas du json", 
                           content_type='application/json')
    assert response.status_code == 400