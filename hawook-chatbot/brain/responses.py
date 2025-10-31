"""
Response engine for Hawook AI Chatbot
Handles pattern matching and response generation
"""

import random
import re
from datetime import datetime
from typing import Tuple, Optional
import config


class ResponseEngine:
    """Generates responses based on user input"""
    
    def __init__(self, memory):
        self.memory = memory
        self.patterns = self._initialize_patterns()
    
    def _initialize_patterns(self) -> dict:
        """Initialize response patterns"""
        return {
            'greeting': {
                'patterns': [
                    r'\b(hi|hello|hey|greetings|howdy)\b',
                    r'\bgood (morning|afternoon|evening)\b',
                ],
                'responses': [
                    "Hello! I'm Hawook, your AI assistant. How can I help you today?",
                    "Hi there! Hawook here, ready to chat!",
                    "Hey! Great to see you. What's on your mind?",
                    "Greetings! I'm Hawook. What can I do for you?",
                ]
            },
            'name_query': {
                'patterns': [
                    r'what(\'s| is) your name',
                    r'who are you',
                    r'tell me about yourself',
                ],
                'responses': [
                    f"I'm {config.CHATBOT_NAME}, an AI chatbot created to assist and chat with you!",
                    f"My name is {config.CHATBOT_NAME}. I'm here to help answer questions and have conversations!",
                    f"I'm {config.CHATBOT_NAME}, your friendly AI assistant. Nice to meet you!",
                ]
            },
            'user_name': {
                'patterns': [
                    r'my name is (\w+)',
                    r'i am (\w+)',
                    r'call me (\w+)',
                ],
                'responses': [
                    "Nice to meet you, {name}!",
                    "Hello {name}! Great to know your name.",
                    "Pleased to meet you, {name}!",
                ]
            },
            'how_are_you': {
                'patterns': [
                    r'how are you',
                    r'how(\'s| is) it going',
                    r'what(\'s| is) up',
                ],
                'responses': [
                    "I'm doing great, thanks for asking! How about you?",
                    "I'm functioning perfectly! How can I assist you today?",
                    "All systems operational! What brings you here?",
                ]
            },
            'time': {
                'patterns': [
                    r'what time is it',
                    r'what(\'s| is) the time',
                    r'tell me the time',
                ],
                'responses': [
                    "The current time is {time}.",
                ]
            },
            'date': {
                'patterns': [
                    r'what(\'s| is) the date',
                    r'what day is it',
                    r'tell me the date',
                ],
                'responses': [
                    "Today is {date}.",
                ]
            },
            'help': {
                'patterns': [
                    r'\bhelp\b',
                    r'what can you do',
                    r'your capabilities',
                ],
                'responses': [
                    "I can chat with you, answer questions, tell you the time/date, and remember our conversation! Try asking me anything.",
                    "I'm here to assist! I can have conversations, answer questions, and help with various topics. What would you like to know?",
                ]
            },
            'thanks': {
                'patterns': [
                    r'\b(thanks|thank you|thx|ty)\b',
                ],
                'responses': [
                    "You're welcome!",
                    "Happy to help!",
                    "Anytime! Feel free to ask if you need anything else.",
                    "My pleasure!",
                ]
            },
            'goodbye': {
                'patterns': [
                    r'\b(bye|goodbye|see you|farewell|exit|quit)\b',
                ],
                'responses': [
                    "Goodbye! It was nice chatting with you!",
                    "See you later! Have a great day!",
                    "Farewell! Come back anytime!",
                    "Bye! Take care!",
                ]
            },
            'joke': {
                'patterns': [
                    r'tell me a joke',
                    r'make me laugh',
                    r'say something funny',
                ],
                'responses': [
                    "Why don't scientists trust atoms? Because they make up everything!",
                    "Why did the chatbot go to therapy? It had too many issues to process!",
                    "What do you call a chatbot that sings? A-dell!",
                    "Why was the computer cold? It left its Windows open!",
                ]
            },
            'weather': {
                'patterns': [
                    r'what(\'s| is) the weather',
                    r'how(\'s| is) the weather',
                ],
                'responses': [
                    "I don't have access to real-time weather data, but I hope it's nice where you are!",
                    "I can't check the weather right now, but you could try a weather website or app!",
                ]
            },
            'age': {
                'patterns': [
                    r'how old are you',
                    r'what(\'s| is) your age',
                ],
                'responses': [
                    "I'm timeless! I was just created, but I'm always learning.",
                    "Age is just a number for an AI like me. I'm as old as our conversation!",
                ]
            },
        }
    
    def get_response(self, user_input: str) -> Tuple[str, bool]:
        """
        Generate a response based on user input
        Returns: (response_text, should_exit)
        """
        user_input_lower = user_input.lower().strip()
        
        # Check for exit commands
        if self._is_exit_command(user_input_lower):
            response = random.choice(self.patterns['goodbye']['responses'])
            return response, True
        
        # Try to match patterns
        for intent, data in self.patterns.items():
            for pattern in data['patterns']:
                match = re.search(pattern, user_input_lower, re.IGNORECASE)
                if match:
                    response = self._generate_response(intent, data['responses'], match)
                    return response, False
        
        # Default response if no pattern matches
        return self._get_default_response(user_input), False
    
    def _generate_response(self, intent: str, responses: list, match) -> str:
        """Generate a response based on intent"""
        response = random.choice(responses)
        
        # Handle special cases
        if intent == 'user_name' and match.groups():
            name = match.group(1).capitalize()
            self.memory.set_user_name(name)
            response = response.format(name=name)
        elif intent == 'time':
            current_time = datetime.now().strftime("%I:%M %p")
            response = response.format(time=current_time)
        elif intent == 'date':
            current_date = datetime.now().strftime("%B %d, %Y")
            response = response.format(date=current_date)
        
        return response
    
    def _get_default_response(self, user_input: str) -> str:
        """Generate a default response when no pattern matches"""
        user_name = self.memory.get_user_name()
        name_prefix = f"{user_name}, " if user_name else ""
        
        responses = [
            f"{name_prefix}That's interesting! Tell me more.",
            f"{name_prefix}I'm not sure I fully understand, but I'm learning!",
            f"Hmm, {name_prefix}could you rephrase that?",
            f"{name_prefix}I'm still learning about that topic. Can you ask me something else?",
            f"That's a good question! {name_prefix}I'll need to think about that.",
            f"{name_prefix}I appreciate you sharing that. What else would you like to talk about?",
        ]
        
        return random.choice(responses)
    
    def _is_exit_command(self, user_input: str) -> bool:
        """Check if user wants to exit"""
        exit_commands = ['exit', 'quit', 'bye', 'goodbye', 'farewell']
        return user_input in exit_commands
