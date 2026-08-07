# 🤖 MCP + CrewAI Local Ollama Demo

<div align="center">

### **🚀 AI Agent Communication using MCP, CrewAI & Local Ollama**

*Built with CrewAI • Model Context Protocol (MCP) • Ollama • Flask API • LiteLLM*

<p>

<img src="https://img.shields.io/badge/CrewAI-Multi--Agent-blue?style=for-the-badge"/>
<img src="https://img.shields.io/badge/MCP-Model%20Context%20Protocol-purple?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Ollama-Local%20LLM-black?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Flask-API-success?style=for-the-badge&logo=flask"/>
<img src="https://img.shields.io/badge/LiteLLM-LLM%20Gateway-orange?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Python-3.10+-yellow?style=for-the-badge&logo=python"/>
<img src="https://img.shields.io/badge/Offline-AI-red?style=for-the-badge"/>

</p>

---

### ⭐ A production-ready demonstration of **Model Context Protocol (MCP)** integrated with **CrewAI** and **Ollama**, enabling AI agents to retrieve structured data from a local Flask server through tools and generate intelligent responses using a local Large Language Model.

</div>

---

# ✨ Project Overview

This project demonstrates how modern AI agents can interact with external systems using the **Model Context Protocol (MCP)**.

Instead of embedding all knowledge inside the LLM, the CrewAI agent retrieves structured student information from a local Flask-based MCP server through a tool, then uses a local Ollama model to analyze and summarize the results.

Everything runs locally, making the system fast, private, and ideal for learning AI agent architectures.

---

# 🚀 Features

- 🤖 CrewAI Agent
- 🔗 Model Context Protocol (MCP)
- 🖥️ Local Ollama LLM
- ⚡ Flask REST API
- 🛠️ LiteLLM Integration
- 📊 Student Database Querying
- 🔒 Fully Offline Execution
- 🚀 Tool-Based Agent Workflow
- 📦 Docker Ready
- 💻 CPU Friendly

---

# 🧠 System Architecture

```text
               User Query

                    │

             CrewAI Agent

                    │

          MCP Tool Invocation

                    │

            Flask MCP Server

                    │

           Student JSON Database

                    │

          Structured Data Response

                    │

          Local Ollama (LLM)

                    │

        Intelligent AI Response
```

---

# ⚡ AI Workflow

```text
User Request

↓

CrewAI Agent

↓

MCP Tool

↓

Flask API

↓

Student Database

↓

Retrieved Data

↓

Local Ollama

↓

AI Analysis

↓

Final Response
```

---

# 🛠️ Technology Stack

| Layer | Technology |
|--------|------------|
| AI Framework | CrewAI |
| Protocol | Model Context Protocol (MCP) |
| API | Flask |
| LLM | Ollama |
| LLM Gateway | LiteLLM |
| Language | Python |
| Database | JSON |
| Deployment | Local / Offline |

---

# 📂 Project Structure

```text
MCP-CrewAI-Demo/

├── MCP/
│   ├── crew.py
│   ├── mcp.server.py
│   ├── student.json
│
├── README.md
```

---

# 🎯 Core Components

## 🤖 CrewAI Agent

- Task Planning
- Tool Calling
- LLM Reasoning
- Response Generation

---

## 🔗 MCP Server

- Flask REST API
- Student Data Access
- Structured JSON Responses
- Tool Integration

---

## 🧠 Local LLM

- Ollama
- LiteLLM Integration
- Offline Inference
- Local Reasoning

---

## 📊 Data Layer

- JSON Database
- Student Records
- Query Filtering
- Dynamic Retrieval

---

# 🚀 API Endpoint

### Query Students

```http
POST /query_students
```

Request

```json
{
  "filter": {
    "marks": {
      "gt": 80
    }
  }
}
```

Response

```json
[
  {
    "name": "Alice",
    "age": 20,
    "marks": 91
  }
]
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/mcp-crewai-demo.git

cd mcp-crewai-demo
```

---

## Install Dependencies

```bash
pip install crewai litellm flask requests
```

---

## Start Ollama

```bash
ollama serve
```

---

## Download Model

```bash
ollama pull granite3-dense:2b
```

Verify installation

```bash
ollama list
```

---

## Start MCP Server

```bash
python MCP/mcp.server.py
```

---

## Run CrewAI Agent

```bash
python MCP/crew.py
```

---

# ⚙️ Configuration

Current Local Model

```text
ollama/granite3-dense:2b
```

Environment

```text
OLLAMA_BASE_URL=http://localhost:11434

OLLAMA_API_BASE=http://localhost:11434
```

To use another model, update the `LLM(...)` configuration in `crew.py`.

---

# 🔧 Troubleshooting

## OpenAI API Errors

Possible Cause

- Request routed to OpenAI instead of Ollama

Solution

- Remove `OPENAI_API_KEY`
- Use `ollama/<model>`
- Verify LiteLLM configuration

---

## Ollama Connection Error

Check

```bash
ollama serve
```

Verify

```bash
http://localhost:11434/api/tags
```

List models

```bash
ollama list
```

---

## MCP Server Error

Start the server

```bash
python MCP/mcp.server.py
```

Ensure the Flask server is running on **Port 5001**.

---

## Windows Encoding Issues

```bash
chcp 65001
```

or

```bash
set PYTHONUTF8=1
```

---

# 🧪 Future Improvements

- Multi-Agent Collaboration
- Multiple MCP Servers
- PostgreSQL Integration
- Authentication
- FastAPI Migration
- Streaming Responses
- LangGraph Integration
- RAG Support
- Docker Compose
- Web Dashboard

---

# 💡 Design Philosophy

This project demonstrates how AI agents can interact with external systems using the **Model Context Protocol (MCP)** rather than relying solely on model knowledge.

By combining CrewAI, Flask APIs, and a local Ollama model, the architecture enables modular, tool-driven reasoning where the agent retrieves real-time structured data before generating responses. The result is a lightweight, extensible, and privacy-focused AI workflow suitable for local development and experimentation.

---

# 📈 Recruiter Highlights

✔ CrewAI

✔ Model Context Protocol (MCP)

✔ AI Agents

✔ Tool Calling

✔ Ollama

✔ LiteLLM

✔ Flask

✔ REST APIs

✔ Local LLM Deployment

✔ Offline AI

✔ Python

✔ Agent Workflows

✔ Multi-Agent Systems

✔ Production-Ready Architecture

✔ AI Tool Integration

✔ Context-Aware Reasoning

---

# ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star**.

It helps others discover the project and supports future improvements.

---

<div align="center">

## 🚀 Built with CrewAI, MCP & Ollama

**Designed to showcase modern AI agents, tool calling, local LLM deployment, and Model Context Protocol integration.**

</div>
