# Autonomous AI Agent

An autonomous AI agent built with **FastAPI**, **Ollama (Qwen 2.5)**, and **python-docx** that accepts a natural language request, generates its own execution plan, executes the plan, performs self-review (Reflection), and produces a professional Microsoft Word (.docx) document.

---

# Features

- FastAPI REST API
- Local LLM using Ollama (Qwen 2.5)
- Autonomous task planning
- Multi-step execution
- Reflection / Self-check
- Microsoft Word (.docx) generation
- Request validation using Pydantic
- Modular architecture
- Runs completely offline (No paid APIs)

---

# Tech Stack

- Python 3.11+
- FastAPI
- Ollama
- Qwen2.5:1.5b
- LangChain
- python-docx
- Pydantic
- Uvicorn

---

# Project Structure

```
ai-agent/
│
├── app/
│   ├── main.py
│   ├── schemas.py
│   ├── llm.py
│   ├── planner.py
│   ├── executor.py
│   ├── reflector.py
│   ├── document_generator.py
│   ├── prompts.py
│   └── __init__.py
│
├── generated/
│
├── requirements.txt
├── README.md
└── .env
```

---

# Agent Workflow

```
User Request
      │
      ▼
Request Validation
      │
      ▼
AI Planner
(Create Execution Plan)
      │
      ▼
Executor
(Generate Complete Document)
      │
      ▼
Reflection
(Self-check & Improve)
      │
      ▼
Word Document Generator
      │
      ▼
JSON Response + DOCX File
```

---

# API

## POST /agent

### Request

```json
{
    "request":"Create a business proposal for an AI chatbot for a hospital."
}
```

---

### Response

```json
{
    "status":"completed",

    "plan":[
        "Analyze request",
        "Identify assumptions",
        "Create proposal outline",
        "Generate proposal",
        "Review proposal",
        "Export Word document"
    ],

    "reflection":"PASS",

    "document_path":"generated/proposal.docx"
}
```

---

# Engineering Improvement

## Reflection / Self-Check

This project implements **Reflection** as the mandatory engineering improvement.

Before generating the final Word document, the AI reviews its own output.

The reflection step checks:

- Grammar
- Professional tone
- Missing sections
- Formatting
- Consistency

If improvements are required, the AI automatically rewrites the document before generating the final output.

### Why Reflection?

Reflection improves document quality without requiring additional user interaction and simulates how modern autonomous AI systems validate their own work before returning results.

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Go to project

```bash
cd ai-agent
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Configure

Create `.env`

```env
MODEL_NAME=qwen2.5:1.5b
```

Start Ollama

```bash
ollama run qwen2.5:1.5b
```

Run FastAPI

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

# Example Test Cases

## Test Case 1 (Standard)

```
Create a business proposal for an AI chatbot for a hospital.
```

---

## Test Case 2 (Complex)

```
Create a project proposal for an AI chatbot for a hospital with a limited budget, missing requirements, and no cloud services. Make reasonable assumptions where information is missing.
```

The agent autonomously creates its execution plan, makes assumptions, generates the proposal, performs self-review, and exports the final Word document.

---

# Design Decisions

- FastAPI was selected for high-performance REST APIs.
- Ollama was used to keep the project fully offline without paid API credits.
- Reflection was chosen as the engineering improvement to improve output quality.
- The planner dynamically generates execution steps instead of relying on hardcoded workflows.
- Modular architecture makes future extensions such as RAG, memory, or tool calling easy to integrate.

---

# Future Improvements

- Conversation Memory
- RAG with Vector Database
- Tool Calling
- Streaming Responses
- Multi-Agent Architecture
- PDF Export
- Database Storage
- Async Execution
- Authentication
- Docker Deployment

---

# Author

Yash Dumbre

Backend Developer | Python | FastAPI | AI Agents