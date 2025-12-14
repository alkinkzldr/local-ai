from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ollama
import requests
import json

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins like ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

class Question(BaseModel):
    question: str

class ChatMessage(BaseModel):
    message: str


llmmodel1 = "llama3.1:latest"
llmmodel2 = "phi4:latest"

@app.get("/")
def root():
    return {"message": "Hello, World!"}


def use_ai(input: str) -> str:
    """Use the AI model to get a response for the given input.

    Args:
        input (str): The input question or message for the AI.

    Returns:
        str: The AI's response.
    """
    data = {
        "model": llmmodel1,
        "messages": [{"role": "user", "content": input}],
        "stream": False
    }
    url = "http://localhost:11434/api/chat"
    response = requests.post(url, json=data)
    response_json = json.loads(response.text)
    ai_output = response_json['message']['content']
    return ai_output

@app.get("/ask")
def ask_question(question: str):
    ai_response = use_ai(question)
    return {"response": ai_response}

@app.post("/chat")
def chat(chat_message: ChatMessage):
    ai_response = use_ai(chat_message.message)
    return {
        "user_message": chat_message.message,
        "ai_response": ai_response
    }
