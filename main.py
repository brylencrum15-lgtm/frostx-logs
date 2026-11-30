
import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/log", methods=["POST"])
def log():
    data = request.get_json(silent=True) or {}

    code = str(data.get("code", "Unknown"))[:100]
    player = str(data.get("player", "Unknown"))[:50]
    brainrot = str(data.get("brainrot", "Unknown"))[:100]
    image = str(data.get("image", ""))[:500]

    webhook = os.environ.get("DISCORD_WEBHOOK")
    if not webhook:
        return jsonify({"error": "Webhook not configured"}), 500

    embed = {
        "title": "💙 FROST.X | REDEEMER LOG",
        "fields": [
            {"name": "CODE", "value": code},
            {"name": "PLAYER", "value": player},
            {"name": "🧠 BRAINROT", "value": brainrot}
        ],
        "color": 3447003
    }

    if image.startswith(("https://", "http://")):
        embed["image"] = {"url": image}

    response = requests.post(
        webhook,
        json={"embeds": [embed]},
        timeout=10
    )

    return jsonify({"sent": response.ok}), 200 if response.ok else 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

