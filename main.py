from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(
    title="Grok 4.1 & Gemini 2.5 FastAPI Wrapper",
    description="A wrapper for calling Grok 4.1 and Gemini 2.5 Flash from OpenRouter via FastAPI",
    root_path="/open-router"
)
# Get API key from environment variable
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY environment variable is not set")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

class Message(BaseModel):
    role: str
    content: str
    reasoning_details: dict = None

class ChatRequest(BaseModel):
    messages: list[Message]
    reasoning: bool = False

class ChatResponse(BaseModel):
    content: str
    reasoning_details: dict = None

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # Prepare messages for OpenAI client
        messages = []
        for msg in request.messages:
            message_dict = {"role": msg.role, "content": msg.content}
            if msg.reasoning_details:
                message_dict["reasoning_details"] = msg.reasoning_details
            messages.append(message_dict)
        
        extra_body = {"reasoning": {"enabled": True}} if request.reasoning else {}
        
        response = client.chat.completions.create(
            model="x-ai/grok-4.1-fast",
            messages=messages,
            extra_body=extra_body
        )
        
        message = response.choices[0].message
        return ChatResponse(
            content=message.content,
            reasoning_details=message.reasoning_details.model_dump() if hasattr(message, 'reasoning_details') and message.reasoning_details else None
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# --------------------------------------------------
# Gemini 2.5 Flash endpoint models and handler
# --------------------------------------------------

class ContentImageUrl(BaseModel):
    url: str

class ContentInputAudio(BaseModel):
    data: str
    format: str

class ContentVideoUrl(BaseModel):
    url: str

class ContentItem(BaseModel):
    type: str
    text: str | None = None
    image_url: ContentImageUrl | None = None
    input_audio: ContentInputAudio | None = None
    video_url: ContentVideoUrl | None = None

class GeminiMessage(BaseModel):
    role: str
    content: list[ContentItem]

class GeminiRequest(BaseModel):
    messages: list[GeminiMessage]
    extra_headers: dict | None = None
    extra_body: dict | None = None

class GeminiResponse(BaseModel):
    content: str

@app.post("/gemini", response_model=GeminiResponse)
async def gemini(request: GeminiRequest):
    try:
        response = client.chat.completions.create(
            model="google/gemini-2.5-flash",
            messages=[m.dict() for m in request.messages],
            extra_headers=request.extra_headers or {},
            extra_body=request.extra_body or {}
        )
        message = response.choices[0].message
        return GeminiResponse(content=message.content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Grok 4.1 FastAPI Wrapper is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)