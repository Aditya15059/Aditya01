"""
Configuration settings for Hawook AI Chatbot
"""

CHATBOT_NAME = "Hawook"
VERSION = "1.0.0"

# Chatbot personality settings
PERSONALITY = {
    "friendly": True,
    "helpful": True,
    "humorous": False,
}

# Response settings
MAX_CONVERSATION_HISTORY = 10
CONFIDENCE_THRESHOLD = 0.6

# Colors for terminal output
COLORS = {
    "user": "cyan",
    "bot": "green",
    "system": "yellow",
    "error": "red",
}
