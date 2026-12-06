# ShopAgent — an AI Agent in Python (FastAPI + OpenAI Agents SDK)

Built step by step in the Simplified Dev Code Camp video
"Build an AI Agent in Python — FastAPI + OpenAI Agents SDK (Free Local Model)".

An agent that does more than talk: it checks real prices, checks live
stock, and places real orders — through tools.

## Files
- `catalog.py` — the shop's data (products, prices, stock, orders) and a
  forgiving product lookup.
- `agent.py` — the OpenAI Agents SDK agent with three `@function_tool`
  tools (`get_price`, `check_stock`, `place_order`), wired to a free
  local model through LiteLLM.
- `main.py` — FastAPI: `GET /` serves the chat page, `POST /ask` runs
  the agent and returns the reply plus the tools it used.
- `index.html` — the one-page chat UI (shows the tool chips under each
  answer).

## Run it
```bash
python3 -m venv venv
source venv/bin/activate
pip install fastapi "uvicorn[standard]" openai-agents litellm
# a local model server (free): https://ollama.com — then `ollama pull qwen2.5:3b`
uvicorn main:app --port 8001
```
Open http://127.0.0.1:8001 and ask about a product, or place an order.

## Going to production
The agent code is identical — swap the `LitellmModel(...)` in `agent.py`
for a hosted model and add your API key.
