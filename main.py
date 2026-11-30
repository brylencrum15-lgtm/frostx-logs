import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/log", methods=["POST"])
def log():
    data = request.get_json(silent=True) or {}

    code = str(data.get("code", ""))[:100]
    player = str(data.get("player", "Unknown"))[:50]

    if not code:
        return jsonify({"error": "Missing code"}), 400

    webhook = os.environ.get("DISCORD_WEBHOOK")
    if not webhook:
        return jsonify({"error": "Webhook not configured"}), 500

    response = requests.post(webhook, json={
        "embeds": [{
            "title": "💙 FROST.X | REDEEMER LOGS",
            "fields": [
                {"name": "CODE DETECTED", "value": code},
                {"name": "PLAYER", "value": player}
            ]
        }]
    }, timeout=10)

    return jsonify({"sent": response.ok}), 200 if response.ok else 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))