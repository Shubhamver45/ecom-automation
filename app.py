# app.py
import os
from flask import Flask, render_template, request, jsonify
from runner import run_order_test

app = Flask(__name__, static_folder="static", template_folder="templates")
orders = []

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/submit-order", methods=["POST"])
def submit_order():
    name = request.form.get("name", "Anonymous")
    email = request.form.get("email", "")
    product = request.form.get("product", "Unknown")
    quantity = request.form.get("quantity", "1")
    address = request.form.get("address", "")
    # store simply in memory for demo/visibility
    orders.append({
        "name": name,
        "email": email,
        "product": product,
        "quantity": quantity,
        "address": address
    })
    return render_template("order_success.html", name=name, product=product, quantity=quantity)

@app.route("/run-test", methods=["POST"])
def run_test_endpoint():
    payload = request.get_json(force=True, silent=True) or {}
    headless = payload.get("headless", True)
    # build a proper server url that Selenium can load
    server_url = request.url_root  # like http://127.0.0.1:5000/
    # Ensure trailing slash removed for consistency
    if server_url.endswith("/"):
        server_url = server_url[:-1]
    result = run_order_test(server_url, headless=headless, timeout=30)
    return jsonify(result)

if __name__ == "__main__":
    # threaded=True is important so the Selenium client can GET pages while
    # /run-test handler is running (development only).
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, threaded=True)
