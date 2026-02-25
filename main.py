import os

from anthropic import BaseModel
from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv(".env")

from pydantic_ai import Agent
agent = Agent(
    f'{os.environ.get("AGENT_DFAULT_MODEL")}',
    instructions='Be concise, reply with one sentence.',
)

app = FastAPI()


class Chat(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/chat")
async def chat(chat_message: Chat):
    result = await agent.run(chat_message.text)
    print(result.output)
    return {"result": result.output}

