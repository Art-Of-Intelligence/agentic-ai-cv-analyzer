import os

from pydantic_ai import Agent
advance_cv_analysis_agent = Agent(
    f'{os.environ.get("AGENT_DFAULT_MODEL")}',
    instructions='Role: Deep CV Intelligence Engine',
)
