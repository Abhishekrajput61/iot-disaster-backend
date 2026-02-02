from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from utils.rules import evaluate_system_mode

app = Flask(__name__)
CORS(app)  # allow frontend access

DATA_FILE = "data/state.json"

def load_state():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_state(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.route("/")
def home():
    return "IoT Disaster Backend Running"

# 🔑 DEVICE DATA INGESTION (like Blynk)
@app.route("/api/device/data", methods=["POST"])
def receive_device_data():
    api_key = request.headers.get("X-API-KEY")
    if api_key != "DEVICE_123":
        return jsonify({"error": "Unauthorized"}), 401

    payload = request.json
    state = load_state()

    # update sensor data
    state["health"] = payload["health"]
    state["location"] = payload["location"]
    state["device"] = payload["device"]
    state["environment"] = payload["environment"]

    # evaluate system mode
    state["system_mode"] = evaluate_system_mode(state)

    save_state(state)
    return jsonify({"status": "data received"})

# 📊 DASHBOARD DATA
@app.route("/api/dashboard", methods=["GET"])
def dashboard_data():
    return jsonify(load_state())

if __name__ == "__main__":
    app.run(debug=True)
