"""
AI Medical Chatbot 2.0 - Backend (Flask)
Tech Stack: Python + Flask + Groq API (LLaMA-3 Vision + Whisper)
"""

import os
import base64
import tempfile
from flask import Flask, request, jsonify, render_template, send_from_directory
from groq import Groq

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# ─── Emergency Keywords (Safety Layer) ────────────────────────────────────────
EMERGENCY_KEYWORDS = [
    "chest pain", "severe chest", "heart attack", "difficulty breathing",
    "can't breathe", "cannot breathe", "stroke", "unconscious", "fainted",
    "seizure", "severe bleeding", "choking", "anaphylaxis", "overdose",
    "suicidal", "suicide", "severe allergic", "cardiac arrest", "stopped breathing",
    "no pulse", "unresponsive", "severe head injury", "poisoning"
]

EMERGENCY_ALERT = (
    "🚨 EMERGENCY ALERT: Based on the symptoms you've described, this may be a "
    "medical emergency. Please call emergency services (112 / 911) IMMEDIATELY "
    "or go to the nearest emergency room. Do not wait. This chatbot cannot replace "
    "emergency medical care.\n\n"
)

SYSTEM_PROMPT = """You are a helpful, empathetic AI health information assistant. 
Your role is to provide general health education and information ONLY.

STRICT RULES:
1. Never diagnose diseases or prescribe medications.
2. Always recommend consulting a licensed doctor for medical concerns.
3. For emergencies, immediately advise calling emergency services.
4. Be clear, calm, and easy to understand.
5. If asked about an image, describe what you observe and provide relevant general health information.
6. Keep responses concise and well-structured.
7. Always end responses with: "Remember: This is general health information only. Please consult a qualified healthcare professional for medical advice."

You can help with: explaining symptoms, general wellness tips, understanding medical terms, first aid basics, and when to seek professional help."""


def check_emergency(text: str) -> bool:
    """Check if text contains emergency keywords."""
    text_lower = text.lower()
    return any(kw in text_lower for kw in EMERGENCY_KEYWORDS)


def get_groq_client():
    api_key = os.environ.get("GROQ_API_KEY", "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")
    if not api_key:
        return None
    return Groq(api_key=api_key)


# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """Handle text + optional image chat."""
    client = get_groq_client()
    if not client:
        return jsonify({"error": "GROQ_API_KEY not set. Please configure your API key."}), 400

    data = request.get_json()
    user_text = data.get("message", "").strip()
    image_b64 = data.get("image_b64")  # base64 string or None
    image_mime = data.get("image_mime", "image/jpeg")

    if not user_text:
        return jsonify({"error": "No message provided."}), 400

    # Build message content
    content = []
    if image_b64:
        content.append({
            "type": "image_url",
            "image_url": {"url": f"data:{image_mime};base64,{image_b64}"}
        })
    content.append({"type": "text", "text": user_text})

    try:
        model = "meta-llama/llama-4-scout-17b-16e-instruct" if image_b64 else "llama-3.3-70b-versatile"
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": content if image_b64 else user_text}
            ],
            max_tokens=700,
            temperature=0.4,
        )
        ai_text = response.choices[0].message.content

        # Safety layer
        is_emergency = check_emergency(user_text) or check_emergency(ai_text)
        if is_emergency:
            ai_text = EMERGENCY_ALERT + ai_text

        return jsonify({"reply": ai_text, "emergency": is_emergency})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/transcribe", methods=["POST"])
def transcribe():
    """Transcribe audio using Whisper via Groq."""
    client = get_groq_client()
    if not client:
        return jsonify({"error": "GROQ_API_KEY not set."}), 400

    if "audio" not in request.files:
        return jsonify({"error": "No audio file."}), 400

    audio_file = request.files["audio"]

    with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as tmp:
        audio_file.save(tmp.name)
        tmp_path = tmp.name

    try:
        with open(tmp_path, "rb") as f:
            transcription = client.audio.transcriptions.create(
                file=("audio.webm", f, "audio/webm"),
                model="whisper-large-v3",
                response_format="text",
                language="en"
            )
        os.unlink(tmp_path)
        return jsonify({"text": transcription})
    except Exception as e:
        os.unlink(tmp_path)
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("=" * 55)
    print("  🏥  AI Medical Chatbot 2.0  |  aparaitech")
    print("=" * 55)
    print("  ➜  http://localhost:5000")
    print("  ➜  Set GROQ_API_KEY env variable before running")
    print("=" * 55)
    app.run(debug=True, port=5000)
