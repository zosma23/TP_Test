# 🧪 Analysis - OrderFlow

## 1. 🧩 Modules identifiés

### 🔹 Calcul
- calculate_total(prices)
- apply_discount(price, percent)
- calculate_order_total(items)

👉 Responsabilité :
- logique métier pure
- aucun accès externe

---

### 🔹 API
- POST /orders

👉 Responsabilité :
- réception des requêtes HTTP
- validation des données
- orchestration des services

---

### 🔹 Service
- send_email(to, database)
- create_order(...)

👉 Responsabilité :
- logique métier intermédiaire
- interaction avec services externes

---

## 2. 🔗 Dépendances

### 🔸 Internes
- fonctions de calcul
- services métier

### 🔸 Framework
- Flask (API)

### 🔸 Externes
- service email (simulation ou réel)

---

 ________________________________________________________________________________________________________________________________
|            Test                      |     Type      |               Pourquoi                                                  |
|______________________________________|_______________|_________________________________________________________________________|
|test_health_returns_ok                |  Integration  |On verifie l'app se lance bine en verifiant que que health nous renvoie  |
|test_create_order_returns_201_        |               |bien un code 200 si 200 ok on renvoie "ok"                               |
when_payload_is_valid                  |  Intégration  |On verifie que si les données sont correcte on a bien un code 200        |
|test_create_order_returns_400_        |               |                                                                         |
when_customer_id_is_missing            |  Intégration  |On verifie la gestion d'erreur si c'est une erreur on envoie le code 400 |
|______________________________________|_______________|_________________________________________________________________________|
|test_send_welcome_email_calls_email_  |     Mock      |On verifie ca envoie la bonne structure de mail                          |
service_once                           |               |                                                                         |
|______________________________________|_______________|_________________________________________________________________________|
|test_calculate_total_adds_all_prices  |    Unitaire   |On verifie que la logique de la somme fonctionne                         |
|test_calculate_total_empty_list_      |               |                                                                         |
returns_zero                           |    Unitaire   |On verifie que si on a bien rien dans la liste on a 0                    |
|test_can_order_when_stock_is_sufficient|   Unitaire   |On verifie que la condition infrieur ou égale est correcte               |
|test_can_order_when_stock_is_insufficient| Unitaire   |On verifie l'erreur si a la condition                                    |
|test_apply_discount_returns_discounted_|   Unitaire   |On verifie que la formule fonctionne correctement                        |
price                                  |               |                                                                         |
|test_apply_discount_raises_error_for_ |    Unitaire   |On verifie que l'erreur fonction a la formule                            |
invalid_percent                        |               |                                                                         |
|______________________________________|_______________|_________________________________________________________________________|



 ________________________________________________________________________________________________________________
|       Fonction         |           Risque              |           Impact                 |       Type         |
|________________________|_______________________________|__________________________________|____________________|
|Calcule Total           | Erreure de calcule ou mauvaise| Financier : Le client paie moins |                    |
|                        | gestion d'un panier vide      | cher que prévu (perte de CA)     |   Test Unitaire    |
|                        |                               | ou trop cher (insatisfaction)    |                    |
|___________________________________________________________________________________________|____________________|
|Création commande       | Enregistrement de données     | Oppérationnel: Impossible de     |                    |
|                        | incomplète ou plantage de     | savoir qui a commandé quoi.      |                    |
|                        | serveur                       | Perte de commande et blocage des | Test d'intégration |
|                        |                               | vente                            |                    |
|___________________________________________________________________________________________|____________________|
|Notification            | L'email n'est pas envoyé ou   | Réputationnel : Le client pense  |                    |
|                        | contient une erreur           | que sa commande n'est pas prise  |     Test Mock      |
|                        |                               | en compte                        |                    |
|___________________________________________________________________________________________|____________________|


# Analyse de Mutation - apply_discount

## Mutation 1 : Changement d'opérateur (- devient +)
- **Impact** : La réduction devient une augmentation de prix.
- **Tests mis en échec** : `test_apply_discount_normal` et `test_apply_discount_hundred_percent`.
- **Conclusion** : Le test de la "valeur normale" est crucial pour détecter les erreurs de logique de calcul de base.

## Mutation 2 : Suppression de la validation du pourcentage
- **Impact** : Le système accepte désormais des pourcentages négatifs ou supérieurs à 100.
- **Tests mis en échec** : `test_apply_discount_invalid_percent`.
- **Conclusion** : Ce test est indispensable pour la sécurité métier du logiciel. Sans lui, une erreur de saisie pourrait entraîner des calculs financiers aberrants sans que le système ne s'en aperçoive.

## Bilan global
Les tests actuels couvrent bien les risques identifiés. Chaque mutation introduite a été détectée par au moins un test, ce qui prouve la robustesse de notre suite de tests.