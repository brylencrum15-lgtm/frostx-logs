
import os
import requests
from datetime import datetime, timezone
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/log", methods=["POST"])
def log():
    data = request.get_json(silent=True) or {}

    def field(name, limit=100):
        return str(data.get(name) or "n/a")[:limit]

    webhook = os.environ.get("DISCORD_WEBHOOK")
    if not webhook:
        return jsonify({"error": "Webhook not configured"}), 500

    embed = {
        "title": "Brainrot Spawned!",
        "description": "A brainrot was detected in-game.",
        "color": 5763719,
        "fields": [
            {"name": "Brainrot", "value": field("brainrot")},
            {"name": "Rarity", "value": field("rarity")},
            {"name": "Code Redeemed", "value": field("code")},
            {"name": "Roblox User", "value": field("player")},
            {"name": "User ID", "value": field("user_id")},
            {"name": "Redeemed In", "value": field("redeemed_in")},
            {"name": "Ping", "value": field("ping")}
        ],
        "footer": {"text": "FROST.X Redeemer Logs"},
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    image = field("image", 500)
    if image.startswith(("https://", "http://")):
        embed["thumbnail"] = {"url": image}

    response = requests.post(
        webhook,
        json={
            "embeds": [embed],
            "allowed_mentions": {"parse": []}
        },
        timeout=10
    )

    return jsonify({"sent": response.ok}), 200 if response.ok else 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
