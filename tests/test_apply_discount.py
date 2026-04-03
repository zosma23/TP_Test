import pytest
from app.calculator import apply_discount

#Test valeur normal
def test_apply_discount_normal():
    assert apply_discount(100, 20) == 80

# Test : 0% (Le prix ne doit pas bouger)
def test_apply_discount_zero_percent():
    assert apply_discount(50, 0) == 50

# Test : 100% (Le produit doit être gratuit)
def test_apply_discount_hundred_percent():
    assert apply_discount(150, 100) == 0

# Test : % invalide (trop haut ou trop bas)
@pytest.mark.parametrize("bad_percent", [-1, 101])
def test_apply_discount_invalid_percent(bad_percent):
    with pytest.raises(ValueError, match="Le pourcentage doit être entre 0 et 100"):
        apply_discount(100, bad_percent)

# # Test : Prix négatif
# def test_apply_discount_negative_price():
#     with pytest.raises(ValueError, match="Le prix ne peut pas être négatif"):
#         apply_discount(-50, 10)