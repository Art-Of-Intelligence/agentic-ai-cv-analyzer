import os

from pydantic_ai import Agent
reception_agent = Agent(
    f'{os.environ.get("AGENT_DFAULT_MODEL")}',
    instructions='Role: Communication + Workflow Control',
)
