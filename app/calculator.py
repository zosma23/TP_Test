def calculate_total(prices: list[float]) -> float:
    return sum(prices)


def can_order(stock: int, quantity: int) -> bool:
    return quantity <= stock


def apply_discount(price: float, percent: float) -> float:
    if price < 0:
        raise ValueError("Le prix doit être positif")
    if percent < 0 or percent > 100:
        raise ValueError("Le pourcentage doit être entre 0 et 100")
    return price * (1 - percent / 100)
    
    

    # if percent < 0 or percent > 100:
    #     raise ValueError("Le pourcentage doit être entre 0 et 100")
    # return price * (1 - percent / 100)

def calculate_order_total(items):
    total = 0
    
    for item in items:
        # On récupère le prix et la quantité pour chaque produit
        prix = item["price"]
        quantite = item["quantity"]

        # Contrainte : prix > 0
        if prix <= 0:
            raise ValueError("Le prix doit être supérieur à 0")

        # Contrainte : quantité > 0
        if quantite <= 0:
            raise ValueError("La quantité doit être supérieure à 0")

        # Somme des produits (Prix x Quantité)
        total += prix * quantite

    return total