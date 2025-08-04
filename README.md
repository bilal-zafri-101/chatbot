# 🤖 AI Chatbot

A powerful, feature-rich AI chatbot built with Python, LangChain, and OpenAI GPT. This chatbot supports multiple interfaces including web UI, CLI, and REST API.

## ✨ Features

- **Multiple Interfaces**: Web UI (Streamlit/Gradio), CLI, and REST API
- **Conversation Memory**: Maintains context across conversations
- **Customizable System Prompts**: Define AI behavior and personality
- **Conversation Management**: Save, load, and clear conversation history
- **Modern UI**: Beautiful, responsive web interfaces
- **REST API**: Full-featured API for integration
- **Configuration Management**: Environment-based configuration
- **Error Handling**: Robust error handling and validation

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ChatBot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Copy the example environment file
   cp env_example.txt .env
   
   # Edit .env and add your OpenAI API key
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Run the chatbot**

   **Web Interface (Streamlit):**
   ```bash
   streamlit run app_streamlit.py
   ```

   **Web Interface (Gradio):**
   ```bash
   python app_gradio.py
   ```

   **Command Line Interface:**
   ```bash
   python cli.py
   ```

   **REST API:**
   ```bash
   python app_fastapi.py
   ```

## 📁 Project Structure

```
ChatBot/
├── chatbot/
│   ├── __init__.py
│   └── core.py              # Core chatbot functionality
├── config.py                # Configuration management
├── app_streamlit.py         # Streamlit web interface
├── app_gradio.py           # Gradio web interface
├── app_fastapi.py          # FastAPI REST API
├── cli.py                  # Command-line interface
├── requirements.txt        # Python dependencies
├── env_example.txt         # Environment variables template
└── README.md              # This file
```

## 🔧 Configuration

The chatbot can be configured using environment variables in the `.env` file:

```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL_NAME=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.7
OPENAI_MAX_TOKENS=1000

# Application Configuration
DEBUG=False
HOST=0.0.0.0
PORT=8000
```

## 🖥️ Usage

### Web Interface (Streamlit)

The Streamlit interface provides a modern, responsive web UI:

- **Chat Interface**: Real-time conversation with the AI
- **System Prompt**: Customize AI behavior
- **Conversation Management**: Save, load, and clear conversations
- **Settings Panel**: Configure model parameters

```bash
streamlit run app_streamlit.py
```

### Web Interface (Gradio)

The Gradio interface offers a lightweight alternative:

```bash
python app_gradio.py
```

### Command Line Interface

For terminal-based interaction:

```bash
python cli.py
```

**CLI Commands:**
- `/help` - Show help message
- `/clear` - Clear conversation history
- `/save` - Save conversation to file
- `/load` - Load conversation from file
- `/prompt` - Show current system prompt
- `/config` - Show configuration
- `/quit` - Exit the chatbot

### REST API

The FastAPI backend provides a full REST API:

```bash
python app_fastapi.py
```

**API Endpoints:**
- `GET /` - API information
- `POST /chat` - Send message and get response
- `GET /history` - Get conversation history
- `DELETE /clear` - Clear conversation history
- `PUT /system-prompt` - Update system prompt
- `POST /save` - Save conversation
- `POST /load` - Load conversation
- `GET /health` - Health check
- `GET /config` - Get configuration

**Example API Usage:**
```bash
# Send a message
curl -X POST "http://localhost:8000/chat" \
     -H "Content-Type: application/json" \
     -d '{"message": "Hello, how are you?"}'

# Get conversation history
curl "http://localhost:8000/history"
```

## 🎯 Examples

### Basic Chat

```python
from chatbot.core import ChatbotCore

# Initialize chatbot
chatbot = ChatbotCore()

# Send a message
response = chatbot.chat("Hello, how are you?")
print(response)
```

### Custom System Prompt

```python
from chatbot.core import ChatbotCore

# Initialize with custom system prompt
system_prompt = """You are a helpful coding assistant. 
You help users with programming questions and provide code examples."""

chatbot = ChatbotCore(system_prompt=system_prompt)
response = chatbot.chat("How do I create a Python function?")
print(response)
```

### Save and Load Conversations

```python
from chatbot.core import ChatbotCore

chatbot = ChatbotCore()

# Have a conversation
chatbot.chat("What is Python?")
chatbot.chat("What are its main features?")

# Save conversation
filename = chatbot.save_conversation("my_conversation.json")

# Load conversation later
chatbot.load_conversation("my_conversation.json")
```

## 🔒 Security

- **API Key Protection**: Never commit your `.env` file to version control
- **Input Validation**: All inputs are validated and sanitized
- **Error Handling**: Sensitive information is not exposed in error messages

## 🛠️ Development

### Adding New Features

1. **Extend the Core**: Add new methods to `ChatbotCore` class
2. **Update Interfaces**: Implement new features in web/CLI interfaces
3. **Add Tests**: Write tests for new functionality
4. **Update Documentation**: Document new features

### Testing

```bash
# Run tests (when implemented)
python -m pytest tests/
```

### Code Style

This project follows PEP 8 style guidelines. Use a linter like `flake8` or `black`:

```bash
pip install black
black .
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) for the powerful LLM framework
- [OpenAI](https://openai.com/) for the GPT models
- [Streamlit](https://streamlit.io/) for the web interface
- [Gradio](https://gradio.app/) for the alternative web interface
- [FastAPI](https://fastapi.tiangolo.com/) for the REST API

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/your-repo/issues) page
2. Create a new issue with detailed information
3. Include your Python version, OS, and error messages

## 🔄 Changelog

### Version 1.0.0
- Initial release
- Core chatbot functionality
- Multiple interfaces (Streamlit, Gradio, CLI, FastAPI)
- Conversation management
- Configuration system 