import os
from dotenv import load_dotenv
load_dotenv(".env")

from pydantic_ai import Agent

agent = Agent(  
    f'{os.environ.get("AGENT_DFAULT_MODEL")}',
    instructions='Be concise, reply with one sentence.',  
)

result = agent.run_sync('Where does "hello world" come from?')  
print(result.output)
"""
The first known use of "hello, world" was in a 1974 textbook about the C programming language.
"""