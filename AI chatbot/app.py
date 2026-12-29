import json
import os
from dotenv import load_dotenv
from flask import Flask, Response, jsonify, render_template, request, stream_with_context
from chatbot.ai import AIConfigurationError, AIServiceError, stream_answer
from chatbot.knowledge import KnowledgeBase

load_dotenv()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024
knowledge = KnowledgeBase("data/college_knowledge.json")


def get_ai_provider():
    return os.getenv("AI_PROVIDER", "ollama").strip().lower()


def is_college_related(message, history):
    text = message.lower()
    terms = (
        "college", "hinduja", "admission", "course", "courses", "bca",
        "b.com", "bcom", "bsc", "b.sc", "bms", "baf", "bbi", "bfm",
        "fees", "fee", "campus", "facility", "facilities", "hostel",
        "library", "eligibility", "prospectus", "contact", "phone",
        "telephone", "address", "located", "location", "apply",
        "cutoff", "merit", "scholarship", "placement",
    )
    if any(term in text for term in terms):
        return True

    follow_up = {"it", "its", "there", "that", "they", "them", "their", "this"}
    words = set(text.replace("?", "").replace(".", "").split())
    if words.intersection(follow_up):
        previous_users = [
            str(item.get("content", "")).lower()
            for item in history[-6:]
            if isinstance(item, dict) and item.get("role") == "user"
        ]
        return any(any(term in previous for term in terms) for previous in previous_users)
    return False


def send_event(event_type, **data):
    return f"data: {json.dumps({'type': event_type, **data}, ensure_ascii=False)}\n\n"


@app.get("/")
def index():
    return render_template("index.html", ai_enabled=get_ai_provider() == "ollama")


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    history = payload.get("history", [])
    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 2000:
        return jsonify({"error": "Please keep messages under 2,000 characters."}), 400
    if not isinstance(history, list):
        history = []

    safe_history = []
    for item in history[-8:]:
        if isinstance(item, dict) and item.get("role") in ("user", "assistant"):
            content = str(item.get("content", ""))[:1500]
            if content.strip():
                safe_history.append({"role": item["role"], "content": content})

    if get_ai_provider() != "ollama":
        return jsonify({"error": "Unsupported AI provider. Configure AI_PROVIDER=ollama."}), 503

    college_question = is_college_related(message, safe_history)
    docs = knowledge.search(message, limit=6) if college_question else []

    @stream_with_context
    def generate():
        try:
            for chunk in stream_answer(message, safe_history, docs):
                yield send_event("token", content=chunk)
            yield send_event("done", sources=[doc["title"] for doc in docs])
        except (AIConfigurationError, AIServiceError) as exc:
            app.logger.exception("Ollama streaming failed")
            yield send_event("error", message=str(exc))
        except Exception:
            app.logger.exception("Unexpected chat streaming error")
            yield send_event("error", message="An unexpected error occurred. Please try again.")

    return Response(generate(), mimetype="text/event-stream", headers={
        "Cache-Control": "no-cache",
        "X-Accel-Buffering": "no",
        "Connection": "keep-alive",
    })


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "ai_configured": get_ai_provider() == "ollama",
        "provider": get_ai_provider(),
        "model": os.getenv("OLLAMA_MODEL", "llama3.2:3b"),
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true",
        threaded=True,
    )
