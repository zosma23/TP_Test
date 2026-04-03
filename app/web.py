from flask import Flask, jsonify, request


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["TESTING"] = True

    orders: list[dict] = []

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.post("/orders")
    def create_order():
        data = request.get_json(silent=True) or {}

        if not data.get("customer_id"):
            return jsonify({"error": "customer_id manquant"}), 400

        if not data.get("items"):
            return jsonify({"error": "items manquant"}), 400

        orders.append(data)
        return jsonify({
            "message": "Commande créée",
            "order_index": len(orders) - 1,
            "order": data,
        }), 201

    return app
