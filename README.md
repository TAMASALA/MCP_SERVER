# MCP + CrewAI Local Ollama Demo

This project runs a local MCP-style Flask server and a CrewAI agent that queries student data through a tool.

## Files

- `MCP/mcp.server.py`: Flask API serving student query endpoint.
- `MCP/crew.py`: CrewAI agent + task that calls the MCP endpoint and summarizes results with a local Ollama model.

## Requirements

- Python 3.10+
- Ollama installed and running
- A local Ollama model pulled (current script uses `granite3-dense:2b`)

Install Python dependencies:

```bash
pip install crewai litellm flask requests
```

## Project Structure

```text
MCP/
  crew.py
  mcp.server.py
  student.json
README.md
```

## Run

Open two terminals from project root (`c:\vinay\test\sample`).

1. Start MCP server:

```bash
python MCP/mcp.server.py
```

2. Start Ollama (if not already running):

```bash
ollama serve
```

3. Ensure model is available:

```bash
ollama pull granite3-dense:2b
ollama list
```

4. Run crew:

```bash
python MCP/crew.py
```

## API Endpoint

`POST /query_students`

Request body:

```json
{
  "filter": { "marks": { "gt": 80 } }
}
```

Response:

```json
[
  { "name": "Alice", "age": 20, "marks": 91 }
]
```

## Configuration

`MCP/crew.py` uses local Ollama via LiteLLM/CrewAI:

- `OLLAMA_BASE_URL=http://localhost:11434`
- `OLLAMA_API_BASE=http://localhost:11434`
- Default model currently configured in code as:
  - `ollama/granite3-dense:2b`

If you want a different local model, update the `LLM(...)` model value in `MCP/crew.py`.

## Troubleshooting

### Error: OpenAI API key / quota / authentication

Cause: Request routed to OpenAI instead of local Ollama.

Fix:

- Ensure `OPENAI_API_KEY` is unset in your shell.
- Keep provider-prefixed model names like `ollama/<model>`.
- Verify `MCP/crew.py` still creates `LLM(model="ollama/...")` and passes it to `Agent(llm=...)`.

### Error: Connection refused / Ollama not reachable

Fix:

- Run `ollama serve`
- Check `http://localhost:11434/api/tags`
- Confirm model exists with `ollama list`

### Error: MCP server not reachable

Fix:

- Start `python MCP/mcp.server.py`
- Confirm server is on port `5001`

### Windows encoding errors (`charmap` / emoji output)

Fix options:

- Use UTF-8 terminal:
  - PowerShell: `chcp 65001`
- Or set:
  - `set PYTHONUTF8=1`
- Or remove non-ASCII characters from `print()` messages.

## Git Quick Start

```bash
git init
git add .
git commit -m "Add MCP server + CrewAI local Ollama integration"
```
