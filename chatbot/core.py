import os
from typing import List, Dict, Any, Optional
from datetime import datetime
import json

from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.chains import LLMChain
from langchain.callbacks import StreamingStdOutCallbackHandler

from config import Config

class ChatbotCore:
    """Core chatbot functionality using LangChain and OpenAI."""
    
    def __init__(self, system_prompt: str = None):
        """Initialize the chatbot with optional system prompt."""
        self.config = Config()
        self.system_prompt = system_prompt or self._get_default_system_prompt()
        
        # Initialize the language model
        self.llm = ChatOpenAI(
            model_name=self.config.OPENAI_MODEL_NAME,
            temperature=self.config.OPENAI_TEMPERATURE,
            max_tokens=self.config.OPENAI_MAX_TOKENS,
            openai_api_key=self.config.OPENAI_API_KEY,
            streaming=True,
            callbacks=[StreamingStdOutCallbackHandler()]
        )
        
        # Initialize conversation memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # Create the conversation chain
        self.conversation_chain = self._create_conversation_chain()
        
        # Conversation history
        self.conversation_history: List[Dict[str, Any]] = []
        
    def _get_default_system_prompt(self) -> str:
        """Get the default system prompt for the chatbot."""
        return """You are a helpful, friendly, and knowledgeable AI assistant. 
        You provide accurate, helpful, and engaging responses to user questions. 
        You can help with a wide variety of topics including:
        - General knowledge and information
        - Programming and technical questions
        - Creative writing and brainstorming
        - Problem-solving and analysis
        - Educational content and explanations
        
        Always be respectful, clear, and concise in your responses. 
        If you're unsure about something, acknowledge the limitations of your knowledge."""
    
    def _create_conversation_chain(self) -> LLMChain:
        """Create the conversation chain with memory."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}")
        ])
        
        return LLMChain(
            llm=self.llm,
            prompt=prompt,
            memory=self.memory,
            verbose=self.config.DEBUG
        )
    
    def chat(self, user_input: str) -> str:
        """Process a user message and return the AI response."""
        try:
            # Add user message to history
            self.conversation_history.append({
                "role": "user",
                "content": user_input,
                "timestamp": datetime.now().isoformat()
            })
            
            # Get response from the conversation chain
            response = self.conversation_chain.run(input=user_input)
            
            # Add AI response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now().isoformat()
            })
            
            return response
            
        except Exception as e:
            error_msg = f"Error processing message: {str(e)}"
            print(error_msg)
            return f"I apologize, but I encountered an error: {str(e)}"
    
    def get_conversation_history(self) -> List[Dict[str, Any]]:
        """Get the full conversation history."""
        return self.conversation_history
    
    def clear_conversation(self):
        """Clear the conversation history and memory."""
        self.conversation_history = []
        self.memory.clear()
    
    def set_system_prompt(self, new_prompt: str):
        """Update the system prompt and recreate the conversation chain."""
        self.system_prompt = new_prompt
        self.conversation_chain = self._create_conversation_chain()
    
    def save_conversation(self, filename: str = None) -> str:
        """Save the conversation history to a JSON file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"conversation_{timestamp}.json"
        
        conversation_data = {
            "timestamp": datetime.now().isoformat(),
            "system_prompt": self.system_prompt,
            "messages": self.conversation_history
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(conversation_data, f, indent=2, ensure_ascii=False)
        
        return filename
    
    def load_conversation(self, filename: str) -> bool:
        """Load a conversation from a JSON file."""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                conversation_data = json.load(f)
            
            self.system_prompt = conversation_data.get("system_prompt", self.system_prompt)
            self.conversation_history = conversation_data.get("messages", [])
            
            # Recreate the conversation chain with the loaded system prompt
            self.conversation_chain = self._create_conversation_chain()
            
            # Rebuild memory from conversation history
            self.memory.clear()
            for message in self.conversation_history:
                if message["role"] == "user":
                    self.memory.chat_memory.add_user_message(message["content"])
                elif message["role"] == "assistant":
                    self.memory.chat_memory.add_ai_message(message["content"])
            
            return True
            
        except Exception as e:
            print(f"Error loading conversation: {str(e)}")
            return False 