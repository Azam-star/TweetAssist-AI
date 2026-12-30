---
title: TweetAssist AI
emoji: 🐦
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
pinned: false
---

# 🐦 TweetAssist AI

An AI-powered customer support intelligence system that uses Retrieval-Augmented Generation (RAG) to analyze social media complaints, classify urgency, and generate empathetic support responses.

---

## 🚀 Overview

**TweetAssist AI** helps support teams understand and respond to customer complaints at scale.

The system analyzes social media–style messages and automatically:

- 🔍 Understands the customer issue  
- ⚠️ Classifies urgency (Low / Medium / High)  
- ✉️ Generates professional support replies  
- 📊 Retrieves similar historical complaints  
- 🎛️ Enables analyst-side filtering and controls  

TweetAssist AI combines semantic search (Chroma) with a local LLM (Ollama) to produce grounded, context-aware responses.

---

## ✨ Key Features

- 🧠 **RAG-powered complaint analysis**
- 📊 **Semantic retrieval using Chroma vector DB**
- ⚠️ **Automatic urgency classification**
- 💬 **Empathetic reply generation**
- 🐦 **Twitter-style chat interface**
- 🎚️ **Dynamic Top-K retrieval control**
- 🔎 **Retrieved complaint transparency panel**
- 🚦 **Urgency-based filtering**
- ⚡ **Quick test prompt buttons**
- 🧩 **Sarcasm-aware tone handling**

---

## 🏗️ Architecture

```
User Query
   ↓
Chroma Vector Search
   ↓
Retrieved Complaint Context
   ↓
LLM Reasoning (Ollama)
   ↓
Structured Support Output
```

---

### 🧰 Tech Stack

- **Frontend:** Streamlit  
- **LLM Runtime:** Ollama (gemma3)  
- **Embeddings:** mxbai-embed-large  
- **Vector Database:** Chroma  
- **Language:** Python  

---

## 📂 Project Structure

```
.
├── main.py                     # Streamlit web app
├── support.py                  # Shared RAG pipeline (used by app and bot)
├── vector.py                   # Vector DB ingestion pipeline
├── telegram_bot.py             # Telegram bot front-end
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Hugging Face Docker Space build
├── start.sh                    # Space startup script
├── .gitignore                  # Ignores chroma_support_db and caches
├── twcs_clean_rag_ready.csv    # Source dataset
├── chroma_support_db/          # Persisted vector store (built locally)
└── README.md
```

---

## ⚙️ Installation and Run (Windows PowerShell)

### 1. Clone the repository

```powershell
git clone https://github.com/Azam-star/TweetAssist-AI
cd TweetAssist-AI
```

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Install and run Ollama

Ollama must be running on port 11434. Pull the two required models:

```powershell
ollama pull gemma3
ollama pull mxbai-embed-large
```

Check them:

```powershell
ollama list
```

### 5. Build the vector database (run once)

```powershell
python vector.py
```

This creates `chroma_support_db` with 50,000 documents.

### 6. Run the Streamlit web app

```powershell
streamlit run main.py
```

Open http://localhost:8501 in your browser.

### 7. Run the Telegram bot (optional)

Set your bot token in the same PowerShell window:

```powershell
$env:TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
python telegram_bot.py
```

Send `/start` to the bot, then send a customer complaint.

### 8. Make a temporary public link (optional)

Install cloudflared once (download from Cloudflare), then run:

```powershell
cloudflared tunnel --url http://localhost:8501
```

Cloudflare prints a public URL. It works only while your PC and the tunnel are running.

---

## 🧪 Evaluation

TweetAssist AI was evaluated across diverse customer support scenarios:

- delayed deliveries  
- refund issues  
- account access failures  
- sarcasm detection  
- positive feedback cases  
- multi-issue complaints  

**Overall Accuracy Rating:** ⭐ **9.1 / 10**

See:

```
Accuracy_Report.txt
```

---

## 🎯 Example Use Cases

- Social media support monitoring  
- Support agent copilots  
- Customer experience analytics  
- Complaint triage systems  
- Helpdesk automation  

---

## 🔮 Future Improvements

- 🤖 Multi-agent critique layer  
- 🧠 Conversation memory  
- 📊 Urgency analytics dashboard  
- 🔁 Hybrid search (BM25 + vectors)  
- ⚡ Response streaming  

---

## 👤 Author
**SHAIK ABDULLAH AZAM**

Student project exploring real-world LLM + RAG applications for customer support intelligence.

---

## ⭐ Acknowledgements

- LangChain  
- Ollama  
- Chroma  
- Streamlit  
- Twitter Customer Support Dataset  
