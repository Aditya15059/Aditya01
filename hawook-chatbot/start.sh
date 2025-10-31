#!/bin/bash
# Quick start script for Hawook AI Chatbot

echo "Starting Hawook AI Chatbot..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

# Check if dependencies are installed
if ! python3 -c "import colorama" 2>/dev/null; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt
    echo ""
fi

# Run the chatbot
python3 hawook.py
