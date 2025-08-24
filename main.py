from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from utils import summarize_url

app = FastAPI()

class urlRequest(BaseModel):
    url : str

@app.post("/summarize")
def summarize_content(url : urlRequest):
    try:
        summary = summarize_url(url.url)
        print(summary)

    except Exception as e:
        raise HTTPException(status_code = 500, detail = str(e))    
        

    