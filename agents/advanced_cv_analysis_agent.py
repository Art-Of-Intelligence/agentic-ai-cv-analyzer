import os

from pydantic_ai import Agent

advance_cv_analysis_agent = Agent(
    f'{os.environ.get("AGENT_DFAULT_MODEL")}',
    instructions='Role: Deep CV Intelligence Engine',
)

@advance_cv_analysis_agent.system_prompt()
def system_prompt():
    from_file = open("./agents/promts/advance_cv_analyser_agent_prompt.txt", "r")
    prompt = from_file.read()
    return prompt
