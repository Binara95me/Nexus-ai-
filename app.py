
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app)

API_KEY = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY) if API_KEY else None

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "NEXUS AI Backend is running"})

@app.route("/chat", methods=["POST"])
@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        if not client:
            return jsonify({"error": "API key is not configured"}), 500

        data = request.get_json(silent=True) or {}
        message = data.get("message") or data.get("text") or data.get("prompt")

        if not message:
            return jsonify({"error": "Message is required"}), 400

        result = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=message
        )

        answer = result.text or "No response received."

        return jsonify({
            "reply": answer,
            "response": answer,
            "answer": answer,
            "text": answer
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
