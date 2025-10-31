"""
Brain module for Hawook AI Chatbot
Contains response logic and memory management
"""

from .responses import ResponseEngine
from .memory import ConversationMemory

__all__ = ['ResponseEngine', 'ConversationMemory']
