import streamlit as st
import os
from datetime import datetime
import json

from chatbot.core import ChatbotCore
from config import Config

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .message-time {
        font-size: 0.8rem;
        color: #666;
        margin-top: 0.5rem;
    }
    .sidebar-header {
        font-size: 1.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables."""
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = None
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'system_prompt' not in st.session_state:
        st.session_state.system_prompt = None

def create_chatbot():
    """Create a new chatbot instance."""
    try:
        config = Config()
        if not config.validate():
            st.error("Please set your OPENAI_API_KEY in the .env file!")
            return None
        
        chatbot = ChatbotCore(system_prompt=st.session_state.system_prompt)
        return chatbot
    except Exception as e:
        st.error(f"Error creating chatbot: {str(e)}")
        return None

def display_message(message, is_user=True):
    """Display a chat message with proper styling."""
    if is_user:
        st.markdown(f"""
        <div class="chat-message user-message">
            <strong>You:</strong><br>
            {message['content']}
            <div class="message-time">{message['timestamp']}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-message assistant-message">
            <strong>AI Assistant:</strong><br>
            {message['content']}
            <div class="message-time">{message['timestamp']}</div>
        </div>
        """, unsafe_allow_html=True)

def main():
    """Main application function."""
    initialize_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🤖 AI Chatbot</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown('<div class="sidebar-header">⚙️ Settings</div>', unsafe_allow_html=True)
        
        # System prompt configuration
        st.subheader("System Prompt")
        default_prompt = """You are a helpful, friendly, and knowledgeable AI assistant. 
        You provide accurate, helpful, and engaging responses to user questions."""
        
        system_prompt = st.text_area(
            "Customize the AI's behavior:",
            value=st.session_state.system_prompt or default_prompt,
            height=150,
            help="This prompt defines how the AI should behave and respond."
        )
        
        if st.button("Update System Prompt"):
            st.session_state.system_prompt = system_prompt
            if st.session_state.chatbot:
                st.session_state.chatbot.set_system_prompt(system_prompt)
            st.success("System prompt updated!")
        
        st.divider()
        
        # Chatbot controls
        st.subheader("Chat Controls")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔄 New Chat"):
                st.session_state.chatbot = create_chatbot()
                st.session_state.messages = []
                st.rerun()
        
        with col2:
            if st.button("🗑️ Clear History"):
                if st.session_state.chatbot:
                    st.session_state.chatbot.clear_conversation()
                st.session_state.messages = []
                st.rerun()
        
        st.divider()
        
        # Export/Import
        st.subheader("Conversation")
        
        if st.button("💾 Save Conversation"):
            if st.session_state.chatbot and st.session_state.messages:
                filename = st.session_state.chatbot.save_conversation()
                st.success(f"Conversation saved to {filename}")
            else:
                st.warning("No conversation to save")
        
        uploaded_file = st.file_uploader("📁 Load Conversation", type=['json'])
        if uploaded_file is not None:
            try:
                conversation_data = json.load(uploaded_file)
                if st.session_state.chatbot:
                    # Save uploaded file temporarily
                    with open("temp_conversation.json", "w") as f:
                        json.dump(conversation_data, f)
                    
                    if st.session_state.chatbot.load_conversation("temp_conversation.json"):
                        st.session_state.messages = st.session_state.chatbot.get_conversation_history()
                        st.success("Conversation loaded successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to load conversation")
                    
                    # Clean up temp file
                    if os.path.exists("temp_conversation.json"):
                        os.remove("temp_conversation.json")
            except Exception as e:
                st.error(f"Error loading conversation: {str(e)}")
        
        st.divider()
        
        # Configuration info
        st.subheader("Configuration")
        config = Config()
        st.write(f"**Model:** {config.OPENAI_MODEL_NAME}")
        st.write(f"**Temperature:** {config.OPENAI_TEMPERATURE}")
        st.write(f"**Max Tokens:** {config.OPENAI_MAX_TOKENS}")
    
    # Main chat area
    if st.session_state.chatbot is None:
        st.session_state.chatbot = create_chatbot()
    
    if st.session_state.chatbot is None:
        st.error("Failed to initialize chatbot. Please check your configuration.")
        return
    
    # Display chat messages
    chat_container = st.container()
    
    with chat_container:
        for message in st.session_state.messages:
            is_user = message['role'] == 'user'
            display_message(message, is_user)
    
    # Chat input
    st.divider()
    
    with st.container():
        user_input = st.chat_input("Type your message here...")
        
        if user_input:
            # Add user message to display
            user_message = {
                'role': 'user',
                'content': user_input,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            st.session_state.messages.append(user_message)
            
            # Get AI response
            with st.spinner("AI is thinking..."):
                ai_response = st.session_state.chatbot.chat(user_input)
            
            # Add AI response to display
            ai_message = {
                'role': 'assistant',
                'content': ai_response,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            st.session_state.messages.append(ai_message)
            
            # Update session state with chatbot's conversation history
            st.session_state.messages = st.session_state.chatbot.get_conversation_history()
            
            st.rerun()

if __name__ == "__main__":
    main() 