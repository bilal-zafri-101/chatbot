#!/usr/bin/env python3
"""
Command-line interface for the AI Chatbot.
"""

import argparse
import sys
import os
from datetime import datetime

from chatbot.core import ChatbotCore
from config import Config

class ChatbotCLI:
    """Command-line interface for the chatbot."""
    
    def __init__(self):
        self.config = Config()
        self.chatbot = None
        self.initialize_chatbot()
    
    def initialize_chatbot(self):
        """Initialize the chatbot instance."""
        try:
            if not self.config.validate():
                print("❌ Error: OPENAI_API_KEY is not set. Please set it in your .env file.")
                print("   Copy env_example.txt to .env and add your OpenAI API key.")
                sys.exit(1)
            
            self.chatbot = ChatbotCore()
            print("✅ Chatbot initialized successfully!")
            print(f"📊 Model: {self.config.OPENAI_MODEL_NAME}")
            print(f"🌡️  Temperature: {self.config.OPENAI_TEMPERATURE}")
            print(f"🔢 Max Tokens: {self.config.OPENAI_MAX_TOKENS}")
            print()
        except Exception as e:
            print(f"❌ Error initializing chatbot: {str(e)}")
            sys.exit(1)
    
    def print_welcome(self):
        """Print welcome message and help."""
        print("🤖 Welcome to AI Chatbot CLI!")
        print("=" * 50)
        print("Commands:")
        print("  /help     - Show this help message")
        print("  /clear    - Clear conversation history")
        print("  /save     - Save conversation to file")
        print("  /load     - Load conversation from file")
        print("  /prompt   - Show current system prompt")
        print("  /config   - Show current configuration")
        print("  /quit     - Exit the chatbot")
        print("=" * 50)
        print("Just type your message to start chatting!")
        print()
    
    def handle_command(self, command: str) -> bool:
        """Handle special commands. Returns True if command was handled."""
        command = command.strip().lower()
        
        if command == "/help":
            self.print_welcome()
            return True
        
        elif command == "/clear":
            self.chatbot.clear_conversation()
            print("🗑️  Conversation history cleared!")
            return True
        
        elif command == "/save":
            filename = self.chatbot.save_conversation()
            print(f"💾 Conversation saved to: {filename}")
            return True
        
        elif command == "/load":
            filename = input("Enter filename to load: ").strip()
            if filename:
                if self.chatbot.load_conversation(filename):
                    print(f"📁 Conversation loaded from: {filename}")
                else:
                    print("❌ Failed to load conversation")
            return True
        
        elif command == "/prompt":
            print("📝 Current system prompt:")
            print("-" * 30)
            print(self.chatbot.system_prompt)
            print("-" * 30)
            return True
        
        elif command == "/config":
            print("⚙️  Current configuration:")
            print(f"  Model: {self.config.OPENAI_MODEL_NAME}")
            print(f"  Temperature: {self.config.OPENAI_TEMPERATURE}")
            print(f"  Max Tokens: {self.config.OPENAI_MAX_TOKENS}")
            print(f"  Debug: {self.config.DEBUG}")
            return True
        
        elif command == "/quit":
            print("👋 Goodbye!")
            return True
        
        return False
    
    def chat_loop(self):
        """Main chat loop."""
        self.print_welcome()
        
        while True:
            try:
                # Get user input
                user_input = input("💬 You: ").strip()
                
                # Check for empty input
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.startswith("/"):
                    if self.handle_command(user_input):
                        if user_input == "/quit":
                            break
                        continue
                
                # Process chat message
                print("🤖 AI: ", end="", flush=True)
                response = self.chatbot.chat(user_input)
                print(response)
                print()
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except EOFError:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}")
                print()

def main():
    """Main function to run the CLI."""
    parser = argparse.ArgumentParser(
        description="AI Chatbot CLI - A powerful chatbot using LangChain and OpenAI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py                    # Start interactive chat
  python cli.py --config           # Show configuration
  python cli.py --help             # Show this help message
        """
    )
    
    parser.add_argument(
        "--config",
        action="store_true",
        help="Show current configuration and exit"
    )
    
    parser.add_argument(
        "--save",
        type=str,
        help="Save current conversation to specified file and exit"
    )
    
    parser.add_argument(
        "--load",
        type=str,
        help="Load conversation from specified file and start chat"
    )
    
    args = parser.parse_args()
    
    # Initialize CLI
    cli = ChatbotCLI()
    
    # Handle special arguments
    if args.config:
        print("⚙️  Configuration:")
        cli.config.print_config()
        return
    
    if args.save:
        filename = cli.chatbot.save_conversation(args.save)
        print(f"💾 Conversation saved to: {filename}")
        return
    
    if args.load:
        if cli.chatbot.load_conversation(args.load):
            print(f"📁 Conversation loaded from: {args.load}")
        else:
            print(f"❌ Failed to load conversation from: {args.load}")
            return
    
    # Start chat loop
    cli.chat_loop()

if __name__ == "__main__":
    main() 