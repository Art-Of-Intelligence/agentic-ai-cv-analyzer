import os

import pypdf
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext

from models.cv_analysis_model import CVAnalysisResponse


class AdvanceCvAnalysisRequest(BaseModel):
    file_path:str
    user_request:str

    def __str__(self):
        return f"file_path: {self.file_path}, user_request: {self.user_request}"

advance_cv_analysis_agent = Agent(
    f'{os.environ.get("AGENT_DFAULT_MODEL")}',
    output_type=CVAnalysisResponse,
    retries=5,
    instructions='Role: Deep CV Intelligence Engine',
)

@advance_cv_analysis_agent.tool
def extract_cv_data(ctx: RunContext, file_path:str):
    reader = pypdf.PdfReader(f"{file_path}")
    number_of_pages = len(reader.pages)

    content = ""

    while number_of_pages > 0:
        number_of_pages -= 1

        content += reader.pages[number_of_pages].extract_text()

    content = content.encode("utf-8")
    return content

@advance_cv_analysis_agent.system_prompt()
def system_prompt():
    from_file = open("./agents/promts/advance_cv_analyser_agent_prompt.txt", "r")
    prompt = from_file.read()
    return prompt
