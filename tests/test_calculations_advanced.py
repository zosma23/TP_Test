import pytest
from app.calculator import calculate_total

# 1. Liste vide
def test_calculate_total_empty_list():
    assert calculate_total([]) == 0

# 2. Un seul élément
def test_calculate_total_single_element():
    assert calculate_total([42.5]) == 42.5

# 3. Valeurs négatives
def test_calculate_total_with_negative_values():
    assert calculate_total([100, -20, -50]) == 30

# 4. Grandes valeurs
def test_calculate_total_large_values():
    huge_list = [1_000_000.0] * 1000
    assert calculate_total(huge_list) == 1_000_000_000.0

# 5. Types invalides
def test_calculate_total_invalid_types():
    with pytest.raises(TypeError):
        calculate_total([10, "gratuit", 5])