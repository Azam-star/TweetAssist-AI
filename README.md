<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:020617,45:0c2a4a,100:1d9bf0&height=230&section=header&text=TweetAssist%20AI&fontSize=52&fontColor=ffffff&animation=twinkling&fontAlignY=38&desc=RAG-Powered%20Customer%20Support%20Intelligence&descAlignY=62&descSize=18" width="100%"/>

<br>

#  TweetAssist AI

### Understand the complaint. Gauge the urgency. Reply with empathy.

A local, privacy-friendly support assistant that reads a customer complaint, searches **50,000 past support tweets**, and writes a grounded analysis with a local LLM, through a **Streamlit web app** or a **Telegram bot**.

<br>

[![GitHub](https://img.shields.io/badge/View%20Repository-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Azam-star/TweetAssist-AI)
[![Setup Guide](https://img.shields.io/badge/Jump%20to-Setup%20Guide-1D9BF0?style=for-the-badge&logo=readthedocs&logoColor=white)](#-setup-guide)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-gemma3-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Chroma](https://img.shields.io/badge/Chroma-Vector%20DB-FF6446?style=for-the-badge)
![Telegram](https://img.shields.io/badge/Telegram-Bot-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)

</div>

<!--
  Add a screenshot or GIF of the app here, for example:
  <p align="center"><img src="docs/demo.gif" width="80%"/></p>
-->

---

## 📌 Contents

[What it does](#-what-is-tweetassist-ai) ·
[Features](#-features) ·
[Architecture](#-architecture) ·
[Project structure](#-project-structure) ·
[Setup guide](#-setup-guide) ·
[Telegram bot](#-run-the-telegram-bot-optional) ·
[Public link](#-share-a-temporary-public-link-optional) ·
[Troubleshooting](#-troubleshooting) ·
[Evaluation](#-evaluation) ·
[Notes](#-important-notes) ·
[Roadmap](#-roadmap)

---

## 🧠 What is TweetAssist AI?

**TweetAssist AI** helps support teams understand and answer customer complaints at scale. You paste or send a complaint, for example:

```text
My order was supposed to arrive 5 days ago and nobody is replying. Great service, really.
```

and the system:

- 🔍 Understands the customer's actual issue (including sarcasm)
- ⚠️ Classifies urgency as Low, Medium or High
- 📊 Retrieves similar historical complaints from the database
- ✉️ Writes a professional, empathetic support reply

Everything runs **locally**: Chroma for semantic search and Ollama for the language model, so no customer text is sent to a cloud LLM.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🧠 **RAG-powered analysis** | Answers are grounded in similar past complaints, not guessed |
| 📊 **Semantic retrieval** | Chroma vector search over about 50,000 support tweets |
| ⚠️ **Urgency classification** | Automatic Low / Medium / High rating |
| 💬 **Empathetic replies** | Professional, on-tone support responses |
| 🧩 **Sarcasm-aware tone** | Handles complaints written as praise |
| 🐦 **Twitter-style chat UI** | Familiar chat interface in Streamlit |
| 🎚️ **Top-K control** | Choose how many similar complaints to retrieve |
| 🔎 **Transparency panel** | See exactly which past complaints were used |
| 🚦 **Urgency filtering** | Filter results by urgency level |
| ⚡ **Quick test prompts** | One-click sample complaints |
| 🤖 **Telegram bot** | Send a complaint in Telegram and get the analysis back |
| 🏠 **Fully local** | Ollama + Chroma, no cloud LLM needed |

---

## 🏗️ Architecture

Both front-ends share one pipeline in `support.py`.

```text
        ┌─────────────────────┐        ┌─────────────────────┐
        │  Streamlit Web App  │        │    Telegram Bot     │
        │      main.py        │        │  telegram_bot.py    │
        └──────────┬──────────┘        └──────────┬──────────┘
                   │                              │
                   └───────────────┬──────────────┘
                                   ▼
                        ┌─────────────────────┐
                        │     support.py      │
                        │   shared pipeline   │
                        └──────────┬──────────┘
                                   │
                                   ▼
                        ┌─────────────────────┐
                        │ Chroma Vector Search│  ← mxbai-embed-large
                        │  (chroma_support_db)│
                        └──────────┬──────────┘
                                   │  similar complaints
                                   ▼
                        ┌─────────────────────┐
                        │  Ollama  (gemma3)   │
                        │   LLM reasoning     │
                        └──────────┬──────────┘
                                   │
                                   ▼
                        ┌─────────────────────┐
                        │ Structured support  │
                        │ output: issue,      │
                        │ urgency, reply      │
                        └─────────────────────┘
```

```text
User complaint → embed → Chroma search → retrieved context → gemma3 → analysis + reply
```

---

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| 🐍 **Python 3.10+** | Core language |
| 🎈 **Streamlit** | Web front-end |
| 🔗 **LangChain** | RAG orchestration |
| 🦙 **Ollama (gemma3)** | Local LLM runtime |
| 🧬 **mxbai-embed-large** | Text embeddings |
| 🗄️ **Chroma** | Vector database |
| 🤖 **python-telegram-bot** | Telegram front-end |
| 🐼 **pandas** | Dataset loading |
| ☁️ **cloudflared** | Optional temporary public link |

---

## 📁 Project Structure

```text
TweetAssist-AI/
├── main.py                      Streamlit web app
├── support.py                   Shared RAG pipeline used by both front-ends
├── telegram_bot.py              Telegram bot
├── vector.py                    One-time vector database builder
├── twcs_clean_rag_ready.csv     Cleaned support-tweet dataset
├── chroma_support_db/           Vector store (built locally, not in Git)
├── requirements.txt             Python dependencies
├── Accuracy_Report.txt          Evaluation results
└── README.md
```

---

# 🚀 Setup Guide

A complete walk-through from a fresh machine to a running app.

## 📋 Prerequisites

| Requirement | Notes |
|---|---|
| **OS** | Windows 10/11, macOS or Linux |
| **Python** | 3.10 or newer |
| **Git** | To clone the repository |
| **Ollama** | Install from [ollama.com](https://ollama.com) |
| **Telegram bot token** | From BotFather, only needed for the Telegram bot |
| **Disk space** | About 8 GB free for models and the vector database |

---

## 1️⃣ Clone the repository

```bash
git clone https://github.com/Azam-star/TweetAssist-AI
cd TweetAssist-AI
```

---

## 2️⃣ Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install dependencies

```bash
python -m pip install -r requirements.txt
```

This installs Streamlit, LangChain, the Ollama bindings, Chroma, python-telegram-bot and the other required packages.

---

## 4️⃣ Install and run Ollama

Ollama must be running on port **11434**. Pull the two required models:

```bash
ollama pull gemma3
ollama pull mxbai-embed-large
```

Check that both are installed:

```bash
ollama list
```

You should see `gemma3:latest` and `mxbai-embed-large:latest`.

If Ollama is not running, start it in a separate terminal:

```bash
ollama serve
```

---

## 5️⃣ Build the vector database (run once)

```bash
python vector.py
```

This reads `twcs_clean_rag_ready.csv` and builds `chroma_support_db`. It takes **several minutes**. When it finishes, the database holds **50,000 documents**.

---

## 6️⃣ Run the Streamlit web app

```bash
streamlit run main.py
```

Open **http://localhost:8501** in your browser.

---

## 🤖 Run the Telegram bot (optional)

Set the bot token in the **same terminal window**, then run the bot.

**Windows PowerShell**

```powershell
$env:TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
python telegram_bot.py
```

**macOS / Linux**

```bash
export TELEGRAM_BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
python telegram_bot.py
```

In Telegram, send `/start` to your bot, then send a customer complaint. The bot replies with an analysis.

> 🔒 Never commit your bot token. Keep it in an environment variable.

---

## 🌍 Share a temporary public link (optional)

Download `cloudflared` from Cloudflare, then run:

```bash
cloudflared tunnel --url http://localhost:8501
```

Cloudflare prints a public URL.

> ⚠️ The link works only while your PC and the tunnel are running, and it **changes every time** you restart cloudflared.

---

## 🛑 Stop everything

- Press **Ctrl+C** in each terminal window to stop Streamlit, the bot or cloudflared.
- Ollama can keep running in the background.

---

## 🧰 Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named telegram` | Install it in the same Python you use: `python -m pip install python-telegram-bot` |
| `ModuleNotFoundError: No module named langchain_ollama` | Install everything: `python -m pip install -r requirements.txt` |
| `listen tcp 127.0.0.1:11434 bind` error | Ollama is already running, so you do not need to run `ollama serve` again |
| Bot says "Set the TELEGRAM_BOT_TOKEN environment variable" | Set the token in the **same terminal window** before running the bot, and do not close the window between the two commands |
| Vector DB build fails with a tokenize error | Keep `BATCH_SIZE` at **100** in `vector.py`. Do not raise it above about 260 |
| App cannot find the CSV file | Run every command from the project folder. The CSV path is relative to the script |

---

## 📝 Important Notes

- 🔒 Do not commit your Telegram bot token. Use an environment variable.
- 🗄️ `chroma_support_db` is **not** in Git. It is rebuilt when you run `vector.py`.
- 🌐 The public tunnel link is temporary and depends on your PC being on.
- ☁️ For a permanent public deployment, use a paid Hugging Face PRO Space, or swap Ollama for a cloud LLM on Streamlit Community Cloud.

---

## 🧪 Evaluation

TweetAssist AI was evaluated across diverse customer-support scenarios:

| Scenario | Covered |
|---|---|
| Delayed deliveries | ✅ |
| Refund issues | ✅ |
| Account access failures | ✅ |
| Sarcasm detection | ✅ |
| Positive feedback | ✅ |
| Multi-issue complaints | ✅ |

**Overall rating: ⭐ 9.1 / 10** from this scenario-based evaluation. Full results are in [`Accuracy_Report.txt`](Accuracy_Report.txt).

---

## 🎯 Use Cases

- Social media support monitoring
- Support-agent copilots
- Complaint triage
- Customer-experience analytics
- Helpdesk automation

---

## ⚠️ Known Limitations

- Needs Ollama running locally, so there is no one-click hosted demo.
- The first vector build takes several minutes and about 8 GB of disk space for models and data.
- Response speed depends on your hardware, since the LLM runs locally.
- The tunnel link is temporary, and the app is not permanently hosted.

---

## 🗺️ Roadmap

- [x] Streamlit web app
- [x] Telegram bot front-end
- [x] Shared pipeline for both front-ends
- [ ] Hosted demo with a cloud LLM option
- [ ] Hybrid search (BM25 + vectors)
- [ ] Response streaming
- [ ] Conversation memory
- [ ] Urgency analytics dashboard
- [ ] Multi-agent critique layer
- [ ] Docker support
- [ ] Automated evaluation with labelled urgency data

---

## 💡 What This Project Demonstrates

- Building a full RAG pipeline: ingestion, embeddings, retrieval and generation
- Running an LLM and embeddings entirely locally with Ollama
- Sharing one backend across two front-ends (web and chat bot)
- Practical evaluation across realistic support scenarios, including sarcasm

---

## 👨‍💻 Author

<div align="center">

### Shaik Abdullah Azam

**B.Tech Artificial Intelligence Student**

Exploring real-world LLM and RAG applications for customer-support intelligence.

<br>

<a href="https://github.com/Azam-star">
<img src="https://img.shields.io/badge/GitHub-Azam--star-181717?style=for-the-badge&logo=github&logoColor=white"/>
</a>

</div>

---

## ⭐ Acknowledgements

- [LangChain](https://www.langchain.com/)
- [Ollama](https://ollama.com/)
- [Chroma](https://www.trychroma.com/)
- [Streamlit](https://streamlit.io/)
- Twitter Customer Support Dataset

---

## ⭐ Support

If you find this project interesting:

- ⭐ Star the repository
- 🍴 Fork the project
- 🐛 Open an issue
- 💡 Suggest an improvement

---

<div align="center">

### Built with 🧠 RAG + 🐍 Python + 🎈 Streamlit

**From an angry tweet to a helpful reply.**

<br>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1d9bf0,50:0c2a4a,100:020617&height=120&section=footer" width="100%"/>

</div>
