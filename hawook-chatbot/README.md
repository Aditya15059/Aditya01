# Hawook AI Chatbot 🤖

A friendly and intelligent AI chatbot built with Python that can engage in conversations, answer questions, and remember context.

## Features

✨ **Intelligent Conversations**: Hawook can understand and respond to various types of queries
🧠 **Memory**: Remembers conversation history and user information
🎨 **Colorful Interface**: Beautiful colored terminal output (with colorama)
⏰ **Time & Date**: Can tell you the current time and date
😄 **Personality**: Friendly and helpful responses
🔧 **Extensible**: Easy to add new response patterns and capabilities

## Installation

1. **Install Python 3.7 or higher** (if not already installed)

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install nltk colorama python-dateutil
   ```

## Usage

Run the chatbot:
```bash
python hawook.py
```

Or make it executable (Linux/Mac):
```bash
chmod +x hawook.py
./hawook.py
```

## What Can Hawook Do?

- **Greetings**: Say hello, good morning, etc.
- **Introductions**: Ask about Hawook or tell it your name
- **Questions**: Ask how it's doing, what time it is, what the date is
- **Help**: Type 'help' to see available commands
- **Jokes**: Ask for a joke to lighten the mood
- **General Chat**: Have a conversation about various topics
- **Exit**: Type 'exit', 'quit', or 'bye' to end the conversation

## Example Conversation

```
You: Hello!
Hawook: Hi there! Hawook here, ready to chat!

You: My name is Alex
Hawook: Nice to meet you, Alex!

You: What time is it?
Hawook: The current time is 02:30 PM.

You: Tell me a joke
Hawook: Why don't scientists trust atoms? Because they make up everything!

You: bye
Hawook: Goodbye! It was nice chatting with you!
```

## Project Structure

```
hawook-chatbot/
├── hawook.py              # Main chatbot application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── brain/
│   ├── __init__.py
│   ├── responses.py      # Response patterns and logic
│   └── memory.py         # Conversation memory management
└── utils/
    ├── __init__.py
    └── nlp.py            # Natural language processing utilities
```

## Customization

### Adding New Response Patterns

Edit `brain/responses.py` and add new patterns to the `_initialize_patterns()` method:

```python
'your_intent': {
    'patterns': [
        r'your regex pattern here',
    ],
    'responses': [
        "Your response here",
    ]
}
```

### Changing Personality

Edit `config.py` to adjust the chatbot's personality and settings:

```python
PERSONALITY = {
    "friendly": True,
    "helpful": True,
    "humorous": True,  # Change to True for more jokes
}
```

## Requirements

- Python 3.7+
- nltk 3.8.1
- colorama 0.4.6
- python-dateutil 2.8.2

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to fork this project and add your own features! Some ideas:
- Add more response patterns
- Integrate with external APIs (weather, news, etc.)
- Add voice input/output
- Create a web interface
- Add machine learning capabilities

## Author

Created with ❤️ for learning and fun!

---

**Enjoy chatting with Hawook!** 🚀
