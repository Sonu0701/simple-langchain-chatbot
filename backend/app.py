# app.py
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

# Initialize FastAPI app
app = FastAPI()

# Allow CORS so frontend can access the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve frontend folder
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

# Initialize Mistral AI model
model = ChatMistralAI(model="mistral-small-2506", temperature=0.9)

# Pydantic model for API request
class ChatRequest(BaseModel):
    message: str
    mode: int  # 1 = Angry, 2 = Funny, 3 = Sad

# Root endpoint → loads UI
@app.get("/")
def root():
    return FileResponse("frontend/index.html")

# Chat endpoint
@app.post("/chat")
def chat(data: ChatRequest):

    if data.mode == 1:
        mode = "You are an angry AI agent. You respond aggressively and impatiently."
    elif data.mode == 2:
        mode = "You are a very funny AI agent. You respond with humor and jokes."
    elif data.mode == 3:
        mode = "You are a very sad AI agent. You respond in a depressed and emotional tone."
    else:
        mode = "You are a neutral AI agent. You respond normally."

    messages = [
        SystemMessage(content=mode),
        HumanMessage(content=data.message)
    ]

    response = model.invoke(messages)

    return {"reply": response.content}