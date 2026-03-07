from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve frontend folder
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Load model
model = ChatMistralAI(model="mistral-small-2506", temperature=0.9)

# Request model
class ChatRequest(BaseModel):
    message: str
    mode: int

# Root → show frontend
@app.get("/")
def serve_frontend():
    return FileResponse("frontend/index.html")

# Chat API
@app.post("/chat")
def chat(data: ChatRequest):

    if data.mode == 1:
        mode = "You are an angry AI agent. You respond aggressively."
    elif data.mode == 2:
        mode = "You are a funny AI agent. You respond with jokes."
    elif data.mode == 3:
        mode = "You are a sad AI agent. You respond emotionally."
    else:
        mode = "You are a neutral AI agent."

    messages = [
        SystemMessage(content=mode),
        HumanMessage(content=data.message)
    ]

    response = model.invoke(messages)

    return {"reply": response.content}