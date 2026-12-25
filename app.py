from flask import Flask, request, jsonify, send_from_directory
import urllib.request
import urllib.error
import json

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json.get("message", "")

    try:
        with open(".env", "r") as f:
            key = f.read().strip().split("=", 1)[1]

        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=" + key

        data = json.dumps({
            "contents": [
                {"parts": [{"text": message}]}
            ]
        }).encode("utf-8")

        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"}
        )

        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode("utf-8"))

        reply = result["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"reply": reply})

    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        return jsonify({"reply": "Error: " + detail}), 500

    except Exception as e:
        return jsonify({"reply": "Error: " + str(e)}), 500


app.run(host="127.0.0.1", port=5000)
