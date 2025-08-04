import gradio as gr
import os
from datetime import datetime
import json

from chatbot.core import ChatbotCore
from config import Config

class GradioChatbot:
    """Gradio interface for the chatbot."""
    
    def __init__(self):
        self.config = Config()
        self.chatbot = None
        self.initialize_chatbot()
    
    def initialize_chatbot(self):
        """Initialize the chatbot instance."""
        try:
            if not self.config.validate():
                print("Warning: OPENAI_API_KEY is not set. Please set it in your .env file.")
                return
            
            self.chatbot = ChatbotCore()
            print("Chatbot initialized successfully!")
        except Exception as e:
            print(f"Error initializing chatbot: {str(e)}")
    
    def chat(self, message, history, system_prompt):
        """Process a chat message and return the response."""
        if not self.chatbot:
            return "Error: Chatbot not initialized. Please check your configuration.", history
        
        try:
            # Update system prompt if provided
            if system_prompt and system_prompt.strip():
                self.chatbot.set_system_prompt(system_prompt.strip())
            
            # Get response from chatbot
            response = self.chatbot.chat(message)
            
            return response, history
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            return error_msg, history
    
    def clear_history(self):
        """Clear the conversation history."""
        if self.chatbot:
            self.chatbot.clear_conversation()
        return [], ""
    
    def save_conversation(self):
        """Save the current conversation."""
        if not self.chatbot:
            return "Error: Chatbot not initialized."
        
        try:
            filename = self.chatbot.save_conversation()
            return f"Conversation saved to {filename}"
        except Exception as e:
            return f"Error saving conversation: {str(e)}"
    
    def load_conversation(self, file):
        """Load a conversation from a file."""
        if not self.chatbot:
            return "Error: Chatbot not initialized.", []
        
        try:
            if file is None:
                return "No file selected.", []
            
            # Save uploaded file temporarily
            temp_path = "temp_conversation.json"
            with open(temp_path, "wb") as f:
                f.write(file.read())
            
            # Load conversation
            if self.chatbot.load_conversation(temp_path):
                # Clean up temp file
                if os.path.exists(temp_path):
                    os.remove(temp_path)
                
                # Convert conversation history to Gradio format
                history = []
                messages = self.chatbot.get_conversation_history()
                
                for i in range(0, len(messages) - 1, 2):
                    if i + 1 < len(messages):
                        user_msg = messages[i]['content']
                        ai_msg = messages[i + 1]['content']
                        history.append([user_msg, ai_msg])
                
                return "Conversation loaded successfully!", history
            else:
                return "Failed to load conversation.", []
                
        except Exception as e:
            return f"Error loading conversation: {str(e)}", []

def create_gradio_interface():
    """Create the Gradio interface."""
    chatbot_app = GradioChatbot()
    
    # Custom CSS for better styling
    custom_css = """
    .gradio-container {
        max-width: 1200px !important;
        margin: 0 auto !important;
    }
    .chat-container {
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        padding: 20px;
        background-color: #fafafa;
    }
    .header {
        text-align: center;
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    """
    
    with gr.Blocks(css=custom_css, title="AI Chatbot") as interface:
        gr.HTML('<h1 class="header">🤖 AI Chatbot</h1>')
        
        with gr.Row():
            with gr.Column(scale=3):
                # Main chat interface
                chatbot = gr.Chatbot(
                    label="Chat",
                    height=500,
                    show_label=True,
                    container=True,
                    bubble_full_width=False
                )
                
                with gr.Row():
                    msg = gr.Textbox(
                        label="Your Message",
                        placeholder="Type your message here...",
                        lines=2,
                        scale=4
                    )
                    send_btn = gr.Button("Send", variant="primary", scale=1)
                
                with gr.Row():
                    clear_btn = gr.Button("Clear History", variant="secondary")
                    save_btn = gr.Button("Save Conversation", variant="secondary")
            
            with gr.Column(scale=1):
                # Sidebar controls
                gr.HTML('<h3>⚙️ Settings</h3>')
                
                system_prompt = gr.Textbox(
                    label="System Prompt",
                    placeholder="Customize the AI's behavior...",
                    lines=5,
                    value="""You are a helpful, friendly, and knowledgeable AI assistant. 
You provide accurate, helpful, and engaging responses to user questions."""
                )
                
                gr.HTML('<h4>📁 Load Conversation</h4>')
                file_input = gr.File(
                    label="Upload JSON file",
                    file_types=[".json"]
                )
                load_btn = gr.Button("Load Conversation", variant="secondary")
                load_status = gr.Textbox(label="Status", interactive=False)
                
                gr.HTML('<h4>📊 Configuration</h4>')
                config_info = gr.Textbox(
                    label="Current Settings",
                    value=f"Model: {chatbot_app.config.OPENAI_MODEL_NAME}\nTemperature: {chatbot_app.config.OPENAI_TEMPERATURE}\nMax Tokens: {chatbot_app.config.OPENAI_MAX_TOKENS}",
                    lines=4,
                    interactive=False
                )
        
        # Event handlers
        def user_input(message, history, system_prompt):
            if not message.strip():
                return "", history
            
            response, new_history = chatbot_app.chat(message, history, system_prompt)
            history.append([message, response])
            return "", history
        
        # Connect components
        send_btn.click(
            user_input,
            inputs=[msg, chatbot, system_prompt],
            outputs=[msg, chatbot]
        )
        
        msg.submit(
            user_input,
            inputs=[msg, chatbot, system_prompt],
            outputs=[msg, chatbot]
        )
        
        clear_btn.click(
            chatbot_app.clear_history,
            outputs=[chatbot, msg]
        )
        
        save_btn.click(
            chatbot_app.save_conversation,
            outputs=[load_status]
        )
        
        load_btn.click(
            chatbot_app.load_conversation,
            inputs=[file_input],
            outputs=[load_status, chatbot]
        )
    
    return interface

if __name__ == "__main__":
    # Create and launch the interface
    interface = create_gradio_interface()
    interface.launch(
        server_name=Config.HOST,
        server_port=Config.PORT,
        share=False,
        debug=Config.DEBUG
    ) 