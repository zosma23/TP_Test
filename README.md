# Projet de tests Python

Petit projet prêt à l'emploi pour comprendre les bases des tests en Python avec **pytest**.

## Contenu

- **tests unitaires** : logique métier simple
- **test avec mock** : simulation d'un service externe
- **test d'intégration** : appel HTTP sur une mini app Flask

## Structure

```bash
python_test_project/
├── app/
│   ├── __init__.py
│   ├── calculator.py
│   ├── services.py
│   └── web.py
├── tests/
│   ├── test_unit_calculator.py
│   ├── test_mock_services.py
│   └── test_integration_web.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation

```bash
python -m venv .venv
```

### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
```

### macOS / Linux

```bash
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Objectif pédagogique

### 1. Test unitaire
Fichier : `tests/test_unit_calculator.py`

Tu testes des fonctions simples :
- addition
- vérification de stock
- remise

### 2. Mock
Fichier : `tests/test_mock_services.py`

Tu apprends à simuler une dépendance externe sans envoyer de vrai email.

### 3. Intégration
Fichier : `tests/test_integration_web.py`

Tu testes une mini API Flask avec :
- `GET /health`
- `POST /orders`

## Manipulations conseillées

1. Casse une fonction dans `calculator.py`
2. Relance `pytest`
3. Observe quel test échoue
4. Corrige
5. Ajoute ton propre test

## Exemple

Dans `app/calculator.py`, remplace temporairement :

```python
def can_order(stock: int, quantity: int) -> bool:
    return quantity <= stock
```

par :

```python
def can_order(stock: int, quantity: int) -> bool:
    return quantity < stock
```

Puis relance `pytest`.
Tu verras immédiatement l'intérêt d'un test automatisé.
