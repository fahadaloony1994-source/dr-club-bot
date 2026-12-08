
import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ.get("BOT_TOKEN")
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"

def send_message(chat_id, text):
    requests.post(
        f"{BASE_URL}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": text
        },
        timeout=20
    )

@app.route("/")
def home():
    return "Dr Club Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    update = request.get_json()

    if not update:
        return "OK"

    message = update.get("message", {})
    chat = message.get("chat", {})
    chat_id = chat.get("id")

    if not chat_id:
        return "OK"

    if message.get("new_chat_members"):
        send_message(
            chat_id,
            "أهلاً وسهلاً بك في نادي الدكتور ❤️ نورتنا!"
        )

    elif message.get("text"):
        text = message["text"]

        if text == "/start":
            reply = "أهلاً بك في بوت نادي الدكتور ❤️ كيف أقدر أساعدك؟"
        else:
            reply = "وصلت رسالتك ❤️ أهلاً بك في نادي الدكتور!"

        send_message(chat_id, reply)

    return "OK"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
