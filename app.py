
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import requests
import os

load_dotenv(override=True)

app = Flask(__name__)

url = os.getenv("LANGFLOW_URL")
api_key = os.getenv("LANGFLOW_API_KEY")
flow_id = os.getenv("LANGFLOW_FLOW_ID")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    question = data.get("message", "")

    if not question.strip():
        return jsonify({"error": "Pertanyaan tidak boleh kosong"}), 400

    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key
    }

    payload = {
        "flow_id": flow_id,
        "input_value": question
    }

    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        answer = result["output"]["text"]

        return jsonify({"answer": answer})

    except requests.exceptions.RequestException:
        return jsonify({"error": "Gagal menghubungi Langflow"}), 502

    except (KeyError, ValueError):
        return jsonify({"error": "Format response tidak sesuai"}), 502


if __name__ == "__main__":
    app.run(debug=True)
