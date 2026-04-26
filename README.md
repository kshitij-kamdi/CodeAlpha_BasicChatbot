# Basic Chatbot

A simple Python-based chatbot that responds to user input with predefined replies. This project demonstrates basic conversational AI using if-elif pattern matching.

## Features

- **Greeting Recognition**: Responds to hello, hi, hey, and greetings
- **Small Talk**: Handles questions like "how are you?" and "what's your name?"
- **Help Command**: Provides guidance on available commands
- **Exit Functionality**: Gracefully exits with "bye", "goodbye", "exit", or "quit"
- **User-Friendly**: Simple command-line interface with continuous conversation loop

## Requirements

- Python 3.x

## Installation

1. Clone or download this repository
2. Navigate to the project directory:
   ```bash
   cd "Basic Chatbot"
   ```

## Usage

Run the chatbot with:

```bash
python python_chatbot.py
```

### Example Conversation

```
==================================================
Welcome to the Simple Chatbot!
Type 'help' for assistance or 'bye' to exit.
==================================================

You: hello
Bot: Hi there! How can I help you today?

You: how are you?
Bot: I'm fine, thanks for asking! How are you doing?

You: what's your name
Bot: I'm a simple chatbot created to assist you!

You: bye
Bot: Goodbye! Have a great day!
```

## Supported Commands

| Input | Response |
|-------|----------|
| hello, hi, hey, greetings | Friendly greeting |
| how are you?, how's it going | Status check |
| what's your name, who are you | Identity |
| help, what can you do | List of capabilities |
| bye, goodbye, exit, quit | Farewell message |

## Project Structure

- `python_chatbot.py` - Main chatbot script containing all functions and logic

## How It Works

The chatbot uses simple pattern matching with if-elif statements to:
1. Accept user input
2. Convert input to lowercase and strip whitespace
3. Match against predefined patterns
4. Return appropriate responses
5. Continue until user exits

## Future Enhancements

- Add natural language processing (NLP) capabilities
- Integrate with APIs for dynamic responses
- Add learning capabilities to remember user preferences
- Implement sentiment analysis
- Add multi-language support

## License

This project is open source and available for educational purposes.
