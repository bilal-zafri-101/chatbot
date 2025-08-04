from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uvicorn
from datetime import datetime

from chatbot.core import ChatbotCore
from config import Config

# Pydantic models for API requests/responses
class ChatRequest(BaseModel):
    message: str
    system_prompt: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    timestamp: str
    conversation_id: Optional[str] = None

class ConversationHistory(BaseModel):
    messages: List[Dict[str, Any]]
    system_prompt: str

class SystemPromptRequest(BaseModel):
    system_prompt: str

class SaveConversationResponse(BaseModel):
    filename: str
    message: str

# Initialize FastAPI app
app = FastAPI(
    title="AI Chatbot API",
    description="A powerful AI chatbot API built with LangChain and OpenAI",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global chatbot instance
chatbot: Optional[ChatbotCore] = None

def get_chatbot() -> ChatbotCore:
    """Dependency to get the chatbot instance."""
    global chatbot
    if chatbot is None:
        config = Config()
        if not config.validate():
            raise HTTPException(status_code=500, detail="Chatbot not properly configured")
        chatbot = ChatbotCore()
    return chatbot

@app.on_event("startup")
async def startup_event():
    """Initialize the chatbot on startup."""
    global chatbot
    try:
        config = Config()
        config.print_config()
        if config.validate():
            chatbot = ChatbotCore()
            print("Chatbot initialized successfully!")
        else:
            print("Warning: Chatbot not properly configured")
    except Exception as e:
        print(f"Error initializing chatbot: {str(e)}")

@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "AI Chatbot API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "chat": "/chat",
            "history": "/history",
            "clear": "/clear",
            "system-prompt": "/system-prompt",
            "save": "/save",
            "load": "/load"
        }
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, chatbot: ChatbotCore = Depends(get_chatbot)):
    """Send a message to the chatbot and get a response."""
    try:
        # Update system prompt if provided
        if request.system_prompt:
            chatbot.set_system_prompt(request.system_prompt)
        
        # Get response from chatbot
        response = chatbot.chat(request.message)
        
        return ChatResponse(
            response=response,
            timestamp=datetime.now().isoformat(),
            conversation_id="current"  # You could implement proper conversation IDs
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing message: {str(e)}")

@app.get("/history", response_model=ConversationHistory)
async def get_history(chatbot: ChatbotCore = Depends(get_chatbot)):
    """Get the current conversation history."""
    try:
        return ConversationHistory(
            messages=chatbot.get_conversation_history(),
            system_prompt=chatbot.system_prompt
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving history: {str(e)}")

@app.delete("/clear")
async def clear_history(chatbot: ChatbotCore = Depends(get_chatbot)):
    """Clear the conversation history."""
    try:
        chatbot.clear_conversation()
        return {"message": "Conversation history cleared successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error clearing history: {str(e)}")

@app.put("/system-prompt")
async def update_system_prompt(
    request: SystemPromptRequest, 
    chatbot: ChatbotCore = Depends(get_chatbot)
):
    """Update the system prompt."""
    try:
        chatbot.set_system_prompt(request.system_prompt)
        return {"message": "System prompt updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating system prompt: {str(e)}")

@app.post("/save", response_model=SaveConversationResponse)
async def save_conversation(
    filename: Optional[str] = None,
    chatbot: ChatbotCore = Depends(get_chatbot)
):
    """Save the current conversation to a file."""
    try:
        saved_filename = chatbot.save_conversation(filename)
        return SaveConversationResponse(
            filename=saved_filename,
            message="Conversation saved successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving conversation: {str(e)}")

@app.post("/load")
async def load_conversation(
    filename: str,
    chatbot: ChatbotCore = Depends(get_chatbot)
):
    """Load a conversation from a file."""
    try:
        success = chatbot.load_conversation(filename)
        if success:
            return {"message": "Conversation loaded successfully"}
        else:
            raise HTTPException(status_code=400, detail="Failed to load conversation")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading conversation: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    global chatbot
    return {
        "status": "healthy",
        "chatbot_initialized": chatbot is not None,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/config")
async def get_config():
    """Get current configuration (without sensitive data)."""
    config = Config()
    return {
        "model_name": config.OPENAI_MODEL_NAME,
        "temperature": config.OPENAI_TEMPERATURE,
        "max_tokens": config.OPENAI_MAX_TOKENS,
        "debug": config.DEBUG,
        "host": config.HOST,
        "port": config.PORT
    }

if __name__ == "__main__":
    config = Config()
    uvicorn.run(
        "app_fastapi:app",
        host=config.HOST,
        port=config.PORT,
        reload=config.DEBUG
    ) 