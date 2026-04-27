# 📄 PDF Analyzer

A FastAPI-based backend service that allows users to upload PDF documents and interact with them using AI. It uses LangChain with support for multiple LLM providers (Google Gemini, Groq, OpenAI, Ollama) to extract, embed, and query content from PDFs.

---

## 🚀 Features

- Upload and process PDF files
- Extract and chunk text from PDFs
- Generate embeddings and store them for semantic search
- Query PDF content using natural language
- Supports multiple LLM providers: **Google Gemini**, **Groq**, **OpenAI**, **Ollama**
- Built with **FastAPI** for fast, async REST API

---

## 🗂️ Project Structure

```
pdf-analyzer/
├── app/
│   ├── __init__.py
│   ├── main.py               # FastAPI app entry point
│   └── routers/
│       └── pdf_router.py     # PDF upload & query routes
├── services/
│   ├── __init__.py
│   ├── embedding_service.py  # Embedding generation & vector store
│   ├── file_service.py       # PDF file handling
│   ├── llm_service.py        # LLM provider integration
│   └── processing_service.py # Text extraction & chunking
├── .env.example              # Environment variable template
├── .gitignore
└── requirements.txt
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/Maraina0012/pdf-analyzer.git
cd pdf-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# or
source venv/bin/activate     # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and fill in your API keys:

```env
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
OPENAI_API_KEY=your_openai_api_key
```

### 5. Run the server

```bash
uvicorn app.main:app --reload
```

API will be available at: `http://localhost:8000`  
Interactive docs at: `http://localhost:8000/docs`

---

## 🔑 Environment Variables

| Variable | Description |
|----------|-------------|
| `GOOGLE_API_KEY` | Google Gemini API key |
| `GROQ_API_KEY` | Groq API key |
| `OPENAI_API_KEY` | OpenAI API key |

> Copy `.env.example` to `.env` and fill in the values. Never commit your `.env` file.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI |
| LLM Orchestration | LangChain, LangGraph |
| LLM Providers | Google Gemini, Groq, OpenAI, Ollama |
| Embeddings | LangChain Embeddings |
| PDF Processing | Python PDF libraries |
| Server | Uvicorn |

---

## 📬 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/pdf/upload` | Upload a PDF file |
| `POST` | `/pdf/query` | Ask a question about the uploaded PDF |

> Full interactive API docs available at `/docs` after running the server.

---

## 📝 License

This project is open source. Feel free to use and modify it.
