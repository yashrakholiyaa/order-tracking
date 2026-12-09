
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Order Tracking Application",
        "status": "Running"
    })

@app.route("/order/<int:order_id>")
def track_order(order_id):
    return jsonify({
        "order_id": order_id,
        "status": "Your order is being processed"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
