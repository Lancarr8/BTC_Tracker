# 📈 BTC-Tracker

Bitcoin monitoring suite via Telegram — built with n8n & Ollama.

![Platform](https://img.shields.io/badge/Platform-n8n-orange)
![Language](https://img.shields.io/badge/Language-Python-blue)
![Bot](https://img.shields.io/badge/Telegram-Bot-2CA5E0)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 📦 Components

### 🔔 n8n Workflows

| Workflow | Interval | Description |
|----------|----------|-------------|
| `15m_BTC_Tracker` | Every 15 min | Alert if BTC > 107k or < 90k |
| `1T_BTC_Tracker_ATH_ATL` | Daily 23:59 | Daily BTC report via Telegram |

### 🤖 Telegram Bot (Ollama)

Local AI assistant via Telegram, powered by **llama3.2** running on Ollama.

- Conversation history per chat
- `/neu` resets the conversation
- Responds in German

---

## ⚙️ Setup

### n8n Workflows

1. Open n8n → Import workflow → select JSON file
2. Set your Telegram Bot Token in the workflow credentials
3. Activate workflow

### Telegram Bot

```bash
pip install -r requirements.txt
cp .env.example .env
# Add your real token to .env
python ollama.py
```

**Requirements:**
- [Ollama](https://ollama.ai) running locally with `llama3.2`
- Telegram Bot Token from [@BotFather](https://t.me/BotFather)

---

## 🏗️ Structure

```
BTC-Tracker/
├── n8n/
│   ├── 15m_BTC_Tracker.json
│   └── 1T_BTC_Tracker_ATH_ATL.json
└── telegram_bot/
    ├── ollama.py
    ├── requirements.txt
    └── .env.example
```