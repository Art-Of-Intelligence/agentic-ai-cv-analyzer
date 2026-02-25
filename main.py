from dotenv import load_dotenv
load_dotenv(".env")
import os
from anthropic import BaseModel
from fastapi import FastAPI
from agents.reception_agent import reception_agent
from agents.advanced_cv_analysis_agent import advance_cv_analysis_agent



app = FastAPI()


class Chat(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/chat")
async def chat(chat_message: Chat):
    result_reception = await reception_agent.run(chat_message.text)
    result_result_ad_cv_an= await advance_cv_analysis_agent.run(chat_message.text)
    return {"result": result_reception.output, "result_result_ad_cv_an" : result_result_ad_cv_an.output}

