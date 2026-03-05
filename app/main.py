from fastapi import FastAPI, HTTPException
from app.schemas import ChatRequest, ChatResponse
from app.services import generate_response

app = FastAPI(title="AI API Demo")


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        response = generate_response(request.message)
        return {"response": response}
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
