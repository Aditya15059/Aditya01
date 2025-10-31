"""
Conversation memory management for Hawook
"""

from datetime import datetime
from typing import List, Dict
import config


class ConversationMemory:
    """Manages conversation history and context"""
    
    def __init__(self):
        self.history: List[Dict] = []
        self.user_name: str = None
        self.context: Dict = {}
        
    def add_message(self, role: str, message: str):
        """Add a message to conversation history"""
        entry = {
            "role": role,
            "message": message,
            "timestamp": datetime.now()
        }
        self.history.append(entry)
        
        # Keep only recent history
        if len(self.history) > config.MAX_CONVERSATION_HISTORY:
            self.history = self.history[-config.MAX_CONVERSATION_HISTORY:]
    
    def get_recent_messages(self, count: int = 5) -> List[Dict]:
        """Get recent messages from history"""
        return self.history[-count:] if self.history else []
    
    def set_user_name(self, name: str):
        """Store user's name"""
        self.user_name = name
        self.context['user_name'] = name
    
    def get_user_name(self) -> str:
        """Retrieve user's name"""
        return self.user_name
    
    def update_context(self, key: str, value):
        """Update conversation context"""
        self.context[key] = value
    
    def get_context(self, key: str):
        """Get value from conversation context"""
        return self.context.get(key)
    
    def clear_history(self):
        """Clear conversation history"""
        self.history = []
    
    def get_conversation_summary(self) -> str:
        """Get a summary of the conversation"""
        if not self.history:
            return "No conversation history yet."
        
        return f"Conversation started with {len(self.history)} messages exchanged."
