import requests
import time

TELEGRAM_TOKEN = "DEIN-TOKEN-HIER"
OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "llama3.2"
SYSTEM_PROMPT = """Du bist ein persoenlicher KI-Assistent von Nico. 
Antworte immer auf Deutsch, kurz und praezise.
Du bist hilfsbereit, direkt und freundlich.
Du hast Zugriff auf Gespraechshistorie und erinnerst dich an fruehere Nachrichten."""

def get_updates(offset=None):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/getUpdates"
    params = {"timeout": 30, "offset": offset}
    try:
        response = requests.get(url, params=params, timeout=35)
        return response.json()
    except Exception as e:
        print(f"Telegram Fehler: {e}")
        return {"ok": False, "result": []}

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": text})

def ask_ollama(message, history):
    if not history:
        history = [{"role": "system", "content": SYSTEM_PROMPT}]
    history.append({"role": "user", "content": message})
    try:
        response = requests.post(OLLAMA_URL, json={
            "model": OLLAMA_MODEL,
            "messages": history,
            "stream": False
        }, timeout=120)
        answer = response.json()["message"]["content"]
        history.append({"role": "assistant", "content": answer})
        return answer, history
    except Exception as e:
        return f"Ollama Fehler: {e}", history

def main():
    print("Bot läuft...")
    offset = None
    chat_histories = {}

    while True:
        updates = get_updates(offset)
        if updates.get("ok"):
            for update in updates["result"]:
                offset = update["update_id"] + 1
                if "message" not in update:
                    continue
                chat_id = update["message"]["chat"]["id"]
                text = update["message"].get("text", "")
                if not text:
                    continue
                if text == "/neu":
                    chat_histories[chat_id] = []
                    send_message(chat_id, "Gespräch zurückgesetzt! 🔄")
                    continue
                print(f"Nachricht: {text}")
                send_message(chat_id, "⏳ Denke nach...")
                if chat_id not in chat_histories:
                    chat_histories[chat_id] = []
                answer, chat_histories[chat_id] = ask_ollama(
                    text, chat_histories[chat_id]
                )
                send_message(chat_id, answer)
        time.sleep(1)

if __name__ == "__main__":
    main()