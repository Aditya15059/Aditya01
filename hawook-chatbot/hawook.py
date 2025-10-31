#!/usr/bin/env python3
"""
Hawook AI Chatbot
A friendly AI assistant for conversations and assistance
"""

import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from colorama import init, Fore, Style
    COLORAMA_AVAILABLE = True
    init(autoreset=True)
except ImportError:
    COLORAMA_AVAILABLE = False
    print("Note: Install colorama for colored output (pip install colorama)")

import config
from brain import ResponseEngine, ConversationMemory
from utils import NLPProcessor


class HawookChatbot:
    """Main chatbot class"""
    
    def __init__(self):
        self.memory = ConversationMemory()
        self.response_engine = ResponseEngine(self.memory)
        self.nlp = NLPProcessor()
        self.running = False
    
    def print_colored(self, text: str, color: str = None):
        """Print colored text if colorama is available"""
        if COLORAMA_AVAILABLE and color:
            color_map = {
                'cyan': Fore.CYAN,
                'green': Fore.GREEN,
                'yellow': Fore.YELLOW,
                'red': Fore.RED,
                'blue': Fore.BLUE,
                'magenta': Fore.MAGENTA,
            }
            print(f"{color_map.get(color, '')}{text}{Style.RESET_ALL}")
        else:
            print(text)
    
    def display_welcome(self):
        """Display welcome message"""
        self.print_colored("\n" + "="*60, "yellow")
        self.print_colored(f"  Welcome to {config.CHATBOT_NAME} AI Chatbot v{config.VERSION}", "yellow")
        self.print_colored("="*60, "yellow")
        self.print_colored("\nI'm Hawook, your friendly AI assistant!", "green")
        self.print_colored("Type 'help' to see what I can do, or 'exit' to quit.\n", "green")
    
    def display_help(self):
        """Display help information"""
        help_text = """
Available Commands:
  - Ask me questions (e.g., "What's your name?", "How are you?")
  - Tell me your name (e.g., "My name is John")
  - Ask for the time or date
  - Request a joke
  - Type 'help' to see this message
  - Type 'exit', 'quit', or 'bye' to end the conversation
  
I can remember our conversation and respond to various topics!
        """
        self.print_colored(help_text, "cyan")
    
    def process_input(self, user_input: str) -> bool:
        """
        Process user input and generate response
        Returns: True if should continue, False if should exit
        """
        # Store user message
        self.memory.add_message("user", user_input)
        
        # Check if it's a help command
        if user_input.lower().strip() == 'help':
            self.display_help()
            return True
        
        # Get response from engine
        response, should_exit = self.response_engine.get_response(user_input)
        
        # Store bot response
        self.memory.add_message("bot", response)
        
        # Display response
        self.print_colored(f"\n{config.CHATBOT_NAME}: {response}\n", "green")
        
        return not should_exit
    
    def run(self):
        """Main chatbot loop"""
        self.running = True
        self.display_welcome()
        
        try:
            while self.running:
                # Get user input
                try:
                    if COLORAMA_AVAILABLE:
                        user_input = input(f"{Fore.CYAN}You: {Style.RESET_ALL}")
                    else:
                        user_input = input("You: ")
                except EOFError:
                    # Handle Ctrl+D
                    self.print_colored("\n\nGoodbye!", "yellow")
                    break
                
                # Skip empty input
                if not user_input.strip():
                    continue
                
                # Process input
                should_continue = self.process_input(user_input)
                
                if not should_continue:
                    self.running = False
        
        except KeyboardInterrupt:
            # Handle Ctrl+C
            self.print_colored("\n\nInterrupted. Goodbye!", "yellow")
        
        finally:
            self.print_colored("\nThank you for chatting with Hawook! Have a great day! 👋\n", "yellow")


def main():
    """Entry point for the chatbot"""
    chatbot = HawookChatbot()
    chatbot.run()


if __name__ == "__main__":
    main()
