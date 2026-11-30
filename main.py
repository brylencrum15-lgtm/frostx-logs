
import os
import random
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BRAINROT_IMAGES = [
    "https://i.imgur.com/8QfQ4YF.jpeg",
    "https://i.imgur.com/6VBx3io.jpeg",
    "https://i.imgur.com/4M7IWwP.jpeg"
]

@app.route("/log", methods=["POST"])
def log():
    data = request.get_json(silent=True) or {}

    code = str(data.get("code", "Unknown"))[:100]
    player = str(data.get("player", "Unknown"))[:50]
    brainrot = str(data.get("brainrot", "Unknown"))[:100]

    webhook = os.environ.get("DISCORD_WEBHOOK")
    if not webhook:
        return jsonify({"error": "Webhook not configured"}), 500

    image = random.choice(BRAINROT_IMAGES)

    response = requests.post(webhook, json={
        "embeds": [{
            "title": "💙 FROST.X | REDEEMER LOG",
            "fields": [
                {"name": "CODE", "value": code},
                {"name": "PLAYER", "value": player},
                {"name": "🧠 BRAINROT", "value": brainrot}
            ],
            "image": {"url": image},
            "color": 3447003
        }]
    }, timeout=10)

    return jsonify({"sent": response.ok}), 200 if response.ok else 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
