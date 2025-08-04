#!/usr/bin/env python3
"""
Basic usage examples for the AI Chatbot.
"""

from chatbot.core import ChatbotCore
from config import Config

def basic_chat_example():
    """Basic chat example."""
    print("=== Basic Chat Example ===")
    
    # Initialize chatbot
    chatbot = ChatbotCore()
    
    # Simple conversation
    messages = [
        "Hello! How are you today?",
        "What can you help me with?",
        "Tell me a joke",
        "Thank you!"
    ]
    
    for message in messages:
        print(f"\nYou: {message}")
        response = chatbot.chat(message)
        print(f"AI: {response}")
    
    print("\n" + "="*50)

def custom_prompt_example():
    """Example with custom system prompt."""
    print("=== Custom System Prompt Example ===")
    
    # Custom system prompt for a coding assistant
    coding_prompt = """You are an expert Python programming assistant. 
    You help users with coding questions, provide code examples, and explain concepts clearly.
    Always provide practical, working code examples when appropriate."""
    
    chatbot = ChatbotCore(system_prompt=coding_prompt)
    
    coding_questions = [
        "How do I create a list comprehension in Python?",
        "What's the difference between a list and a tuple?",
        "Show me how to handle exceptions in Python"
    ]
    
    for question in coding_questions:
        print(f"\nYou: {question}")
        response = chatbot.chat(question)
        print(f"AI: {response}")
    
    print("\n" + "="*50)

def conversation_memory_example():
    """Example demonstrating conversation memory."""
    print("=== Conversation Memory Example ===")
    
    chatbot = ChatbotCore()
    
    # Start a conversation about a topic
    print("You: My name is Alice")
    chatbot.chat("My name is Alice")
    
    print("You: What's my name?")
    response = chatbot.chat("What's my name?")
    print(f"AI: {response}")
    
    print("You: I'm a software developer")
    chatbot.chat("I'm a software developer")
    
    print("You: What do you know about me?")
    response = chatbot.chat("What do you know about me?")
    print(f"AI: {response}")
    
    print("\n" + "="*50)

def save_load_example():
    """Example of saving and loading conversations."""
    print("=== Save/Load Conversation Example ===")
    
    # Create first chatbot and have a conversation
    chatbot1 = ChatbotCore()
    
    print("Having a conversation with chatbot1...")
    chatbot1.chat("Hello! I'm learning about AI")
    chatbot1.chat("What is machine learning?")
    chatbot1.chat("That's interesting!")
    
    # Save the conversation
    filename = chatbot1.save_conversation("example_conversation.json")
    print(f"Conversation saved to: {filename}")
    
    # Create second chatbot and load the conversation
    chatbot2 = ChatbotCore()
    success = chatbot2.load_conversation(filename)
    
    if success:
        print("Conversation loaded successfully!")
        print("You: What did we talk about earlier?")
        response = chatbot2.chat("What did we talk about earlier?")
        print(f"AI: {response}")
    else:
        print("Failed to load conversation")
    
    print("\n" + "="*50)

def configuration_example():
    """Example showing configuration options."""
    print("=== Configuration Example ===")
    
    config = Config()
    config.print_config()
    
    # Show how to use different configurations
    print("\nYou can customize the chatbot behavior by modifying the .env file:")
    print("- OPENAI_MODEL_NAME: Choose different GPT models")
    print("- OPENAI_TEMPERATURE: Control response creativity (0.0-1.0)")
    print("- OPENAI_MAX_TOKENS: Limit response length")
    
    print("\n" + "="*50)

def main():
    """Run all examples."""
    print("🤖 AI Chatbot Examples")
    print("=" * 50)
    
    try:
        # Check if API key is configured
        config = Config()
        if not config.validate():
            print("❌ Error: OPENAI_API_KEY is not set!")
            print("Please set your OpenAI API key in the .env file.")
            return
        
        # Run examples
        basic_chat_example()
        custom_prompt_example()
        conversation_memory_example()
        save_load_example()
        configuration_example()
        
        print("✅ All examples completed successfully!")
        
    except Exception as e:
        print(f"❌ Error running examples: {str(e)}")

if __name__ == "__main__":
    main() 