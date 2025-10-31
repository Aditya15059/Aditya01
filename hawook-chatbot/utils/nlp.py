"""
Natural Language Processing utilities for Hawook
"""

import re
from typing import List, Set


class NLPProcessor:
    """Handles basic NLP tasks"""
    
    def __init__(self):
        self.stop_words = self._load_stop_words()
    
    def _load_stop_words(self) -> Set[str]:
        """Load common stop words"""
        return {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'will', 'with', 'the', 'this', 'but', 'they', 'have',
            'had', 'what', 'when', 'where', 'who', 'which', 'why', 'how'
        }
    
    def tokenize(self, text: str) -> List[str]:
        """Split text into tokens"""
        # Convert to lowercase and split by whitespace and punctuation
        tokens = re.findall(r'\b\w+\b', text.lower())
        return tokens
    
    def remove_stop_words(self, tokens: List[str]) -> List[str]:
        """Remove common stop words from tokens"""
        return [token for token in tokens if token not in self.stop_words]
    
    def extract_keywords(self, text: str) -> List[str]:
        """Extract keywords from text"""
        tokens = self.tokenize(text)
        keywords = self.remove_stop_words(tokens)
        return keywords
    
    def calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate simple similarity between two texts"""
        tokens1 = set(self.tokenize(text1))
        tokens2 = set(self.tokenize(text2))
        
        if not tokens1 or not tokens2:
            return 0.0
        
        intersection = tokens1.intersection(tokens2)
        union = tokens1.union(tokens2)
        
        return len(intersection) / len(union) if union else 0.0
    
    def detect_question(self, text: str) -> bool:
        """Detect if text is a question"""
        question_words = ['what', 'when', 'where', 'who', 'why', 'how', 'is', 'are', 'can', 'could', 'would', 'should']
        text_lower = text.lower().strip()
        
        # Check for question mark
        if text_lower.endswith('?'):
            return True
        
        # Check for question words at the start
        first_word = text_lower.split()[0] if text_lower.split() else ''
        return first_word in question_words
    
    def get_sentiment(self, text: str) -> str:
        """Basic sentiment analysis"""
        positive_words = {'good', 'great', 'awesome', 'excellent', 'happy', 'love', 'wonderful', 'fantastic', 'nice', 'best'}
        negative_words = {'bad', 'terrible', 'awful', 'hate', 'worst', 'horrible', 'sad', 'angry', 'poor', 'disappointing'}
        
        tokens = set(self.tokenize(text))
        
        positive_count = len(tokens.intersection(positive_words))
        negative_count = len(tokens.intersection(negative_words))
        
        if positive_count > negative_count:
            return 'positive'
        elif negative_count > positive_count:
            return 'negative'
        else:
            return 'neutral'
