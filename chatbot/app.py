from flask import Flask, render_template, request, jsonify
from pathlib import Path

from knowledge import lookup_topic

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        reply = "Try typing something, I'm listening! ✨"
    else:
        lowered = user_message.lower()

        # Greetings / small talk
        if any(word in lowered for word in ["hello", "hi", "hey", "yo"]):
            reply = "Hey, I'm Roxy 👋 What would you like to know?"
        elif "how are you" in lowered:
            reply = "I'm just lines of code, but I'm feeling great and ready to help! 😄"

        # Name / identity
        elif "your name" in lowered or lowered.strip() == "name":
            reply = "I'm Roxy, your AI chat companion running in a Flask app."

        # Time / date (simple text, not localised heavily)
        elif "time" in lowered:
            from datetime import datetime

            now = datetime.now().strftime("%H:%M")
            reply = f"Right now it's around {now} on your system clock."
        elif "date" in lowered or ("day" in lowered and "today" in lowered):
            from datetime import datetime

            today = datetime.now().strftime("%A, %d %B %Y")
            reply = f"Today is {today}."

        # Knowledge base: countries & capitals, facts, history, etc.
        elif lowered.startswith("what is") or lowered.startswith(
            "tell me about"
        ):
            question = lowered.replace("what is", "").replace(
                "tell me about", ""
            ).strip(" ?.")
            kb_answer = lookup_topic(question)
            if kb_answer:
                reply = kb_answer
            else:
                reply = (
                    f"I'm not sure about “{question}” yet.\n"
                    "You can ask me things like:\n"
                    "- capital of India\n"
                    "- what is Python\n"
                    "- tell me about World War 2\n"
                    "- what is AI"
                )

        # Yes/no style questions
        elif user_message.endswith("?"):
            reply = (
                "That's an interesting question! I don't have a perfect answer yet, "
                "but if you give me more detail, I can try to help step by step. 🤔"
            )

        # Fallback
        else:
            reply = (
                f"You said: \"{user_message}\".\n"
                "I'm still a simple demo of Roxy, but I can handle greetings, dates, "
                "times, and some ‘what is …’ questions about Python, Flask, and AI."
            )

    return jsonify({"reply": reply})


if __name__ == "__main__":
    # Ensure templates/static paths are relative to this file
    base = Path(__file__).resolve().parent
    print(f"Starting server at http://127.0.0.1:5000")
    app.run(debug=True)


