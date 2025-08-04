#!/usr/bin/env python3
"""
Main run script for the AI Chatbot.
Allows users to choose which interface to launch.
"""

import sys
import os
import subprocess
from config import Config

def print_banner():
    """Print the application banner."""
    print("🤖 AI Chatbot")
    print("=" * 50)
    print("A powerful chatbot built with Python, LangChain, and OpenAI")
    print("=" * 50)

def print_menu():
    """Print the interface selection menu."""
    print("\nChoose an interface to launch:")
    print("1. 🌐 Streamlit Web Interface")
    print("2. 🖥️  Gradio Web Interface")
    print("3. 💻 Command Line Interface")
    print("4. 🔌 REST API Server")
    print("5. 📚 Run Examples")
    print("6. ⚙️  Show Configuration")
    print("0. 🚪 Exit")
    print()

def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = [
        'streamlit',
        'gradio', 
        'fastapi',
        'uvicorn',
        'langchain',
        'openai'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\nPlease install missing packages with:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def check_config():
    """Check if configuration is properly set up."""
    config = Config()
    if not config.validate():
        print("❌ Configuration Error:")
        print("   OPENAI_API_KEY is not set in your .env file")
        print("\nTo fix this:")
        print("1. Copy env_example.txt to .env")
        print("2. Add your OpenAI API key to the .env file")
        print("3. Restart the application")
        return False
    return True

def run_streamlit():
    """Launch the Streamlit interface."""
    print("🚀 Launching Streamlit interface...")
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app_streamlit.py"])
    except KeyboardInterrupt:
        print("\n👋 Streamlit interface closed")

def run_gradio():
    """Launch the Gradio interface."""
    print("🚀 Launching Gradio interface...")
    try:
        subprocess.run([sys.executable, "app_gradio.py"])
    except KeyboardInterrupt:
        print("\n👋 Gradio interface closed")

def run_cli():
    """Launch the CLI interface."""
    print("🚀 Launching CLI interface...")
    try:
        subprocess.run([sys.executable, "cli.py"])
    except KeyboardInterrupt:
        print("\n👋 CLI interface closed")

def run_fastapi():
    """Launch the FastAPI server."""
    print("🚀 Launching FastAPI server...")
    try:
        subprocess.run([sys.executable, "app_fastapi.py"])
    except KeyboardInterrupt:
        print("\n👋 FastAPI server stopped")

def run_examples():
    """Run the example scripts."""
    print("🚀 Running examples...")
    try:
        subprocess.run([sys.executable, "examples/basic_usage.py"])
    except KeyboardInterrupt:
        print("\n👋 Examples stopped")

def show_config():
    """Show current configuration."""
    config = Config()
    config.print_config()

def main():
    """Main function."""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check configuration
    if not check_config():
        print("\n⚠️  You can still run the application, but it may not work properly without an API key.")
        response = input("Continue anyway? (y/N): ").strip().lower()
        if response != 'y':
            sys.exit(1)
    
    while True:
        print_menu()
        
        try:
            choice = input("Enter your choice (0-6): ").strip()
            
            if choice == "0":
                print("👋 Goodbye!")
                break
            elif choice == "1":
                run_streamlit()
            elif choice == "2":
                run_gradio()
            elif choice == "3":
                run_cli()
            elif choice == "4":
                run_fastapi()
            elif choice == "5":
                run_examples()
            elif choice == "6":
                show_config()
            else:
                print("❌ Invalid choice. Please enter a number between 0 and 6.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    main() 