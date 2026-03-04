import shutil
from typing import Annotated

import pypdf
from dotenv import load_dotenv
from fastapi.params import File, Form
from pypdf import PdfReader

load_dotenv(".env")
import os
from anthropic import BaseModel
from fastapi import FastAPI, UploadFile
from agents.reception_agent import reception_agent
from agents.advanced_cv_analysis_agent import advance_cv_analysis_agent



app = FastAPI()


class Chat(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/chat")
async def chat(file: Annotated[UploadFile, File(...)],prompt:str = Form(...)):
    # result_reception = await reception_agent.run(chat_message.text)
    # print(result_reception)

    # Use a temporary file or process directly in memory for small files
    with open(f"temp_{file.filename}", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        # Process the PDF using pypdf
        reader = pypdf.PdfReader(f"temp_{file.filename}")
        number_of_pages = len(reader.pages)

        content = ""

        while number_of_pages > 0:
            number_of_pages -= 1

            content += reader.pages[number_of_pages].extract_text()

        content = content.encode("utf-8")
        print(content)


    result_result_ad_cv_an= await advance_cv_analysis_agent.run(f"{content},{prompt}")
    # print(result_reception)
    # print(result_result_ad_cv_an)
    return {"result_result_ad_cv_an" : result_result_ad_cv_an.output}

@app.post("/temp-cv-analysis")
async def chat(file: Annotated[UploadFile, File(...)]):
    try:
        # Use a temporary file or process directly in memory for small files
        with open(f"temp_{file.filename}", "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process the PDF using pypdf
        reader = pypdf.PdfReader(f"temp_{file.filename}")
        number_of_pages = len(reader.pages)

        content = ""

        while number_of_pages > 0:
            number_of_pages -= 1

            content += reader.pages[number_of_pages].extract_text()

        content = content.encode("utf-8")
        print(content)

        return {"filename": file.filename, "pages": number_of_pages, "message": "File processed successfully"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        file.file.close()
        # Clean up the temporary file
        # os.remove(f"temp_{file.filename}")

