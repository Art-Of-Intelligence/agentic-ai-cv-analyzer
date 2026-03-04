import os

from pydantic_ai import Agent, _system_prompt

advance_cv_analysis_agent = Agent(
    f'{os.environ.get("AGENT_DFAULT_MODEL")}',
    instructions='Role: Deep CV Intelligence Engine',
)

@advance_cv_analysis_agent.system_prompt()
def system_prompt():
    return "You need to analyse deep about CV"
