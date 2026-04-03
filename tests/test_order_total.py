import pytest
from app.calculator import calculate_order_total

# 1. Vérifie le calcul de base (Somme des produits)
def test_calculate_total_standard():
    items = [
        {"price": 10, "quantity": 2}, # 20
        {"price": 5, "quantity": 3}   # 15
    ]
    # On s'attend à 20 + 15 = 35
    assert calculate_order_total(items) == 35

# 2. Vérifie la contrainte : Quantité > 0
def test_error_when_quantity_is_zero():
    items = [{"price": 10, "quantity": 0}]
    # On vérifie que le code lève bien une erreur
    with pytest.raises(ValueError):
        calculate_order_total(items)

# 3. Vérifie la contrainte : Prix > 0
def test_error_when_price_is_negative():
    items = [{"price": -1, "quantity": 1}]
    # On vérifie que le code lève bien une erreur
    with pytest.raises(ValueError):
        calculate_order_total(items)

# 4. Cas particulier : Panier vide
def test_calculate_total_empty():
    assert calculate_order_total([]) == 0