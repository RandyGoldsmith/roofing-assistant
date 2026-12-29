from fastapi import FastAPI
from pydantic import BaseModel, Field, ConfigDict
from bedrock_client import ask_model

app = FastAPI()

## request model (the shape of it)
class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    model_config = ConfigDict(str_strip_whitespace=True)

## response model (the shape of it)
class AskResponse(BaseModel):
    answer: str

## Decorator means hand the function below to something and let it do something with the function
## In FastAPI, decorators register routes
@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest) -> AskResponse:
    return AskResponse(answer=ask_model(request.question))
