# 🌾 Kishan Mitra AI

A Retrieval-Augmented Generation (RAG) application built using

- FastAPI
- Gemini API
- Qdrant Vector Database
- PyMuPDF
- HTML/CSS/JavaScript

---

## Features

- Upload Agriculture PDFs
- Automatic Text Extraction
- Chunking
- Gemini Embeddings
- Qdrant Semantic Search
- AI Question Answering
- Source Page References

---

## Install

```bash
pip install -r requirements.txt
```

---

## Run Qdrant

```bash
docker run -p 6333:6333 qdrant/qdrant
```

---

## Run FastAPI

```bash
uvicorn app:app --reload
```

---

## Open

```
http://127.0.0.1:8000/docs
```

---

## Folder Structure

```
config/
api/
services/
database/
frontend/
uploads/
static/
```

---

Developed using

- Python
- FastAPI
- Gemini
- Qdrant