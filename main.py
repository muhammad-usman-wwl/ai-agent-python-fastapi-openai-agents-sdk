"""FastAPI turns the agent into a service: one page, one endpoint.
The /ask response includes the names of the tools the agent
actually called, so the proof travels with the answer."""
from pathlib import Path

from agents import Runner, ToolCallItem
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from agent import agent

app = FastAPI(title="ShopAgent API")

PAGE = Path(__file__).with_name("index.html").read_text()


class Ask(BaseModel):
    message: str


@app.get("/", response_class=HTMLResponse)
def home():
    return PAGE


@app.post("/ask")
async def ask(body: Ask):
    result = await Runner.run(agent, body.message)
    tools = []
    for item in result.new_items:
        if isinstance(item, ToolCallItem):
            name = getattr(item.raw_item, "name", None)
            if name and name not in tools:
                tools.append(name)
    return {"reply": result.final_output, "tools": tools}
