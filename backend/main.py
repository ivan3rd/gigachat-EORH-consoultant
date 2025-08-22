from fastapi import FastAPI
from pydantic import BaseModel

from ai import assistant

# schemas
class RequestSchema(BaseModel):
    input: str


# App
app = FastAPI()


# API
@app.post('/ask')
def post_ask(data: RequestSchema) -> str:
    return assistant.request(data.input)
