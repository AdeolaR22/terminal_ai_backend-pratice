# Terminal AI Assistant

A simple AI assistant built with Python and Google's Gemini API. It runs in the terminal, accepts questions from users, and displays AI-generated answers.

## Features

- Connects to Google's Gemini API.
- Loads the API key securely from a `.env` file.
- Uses a system prompt to guide the assistant's behaviour.
- Accepts multiple questions in one session.
- Supports `exit` and `quit` commands.
- Displays the model name and token usage when available.
- Handles missing API keys, authentication errors, rate limits, and unexpected errors.

## Technologies

- Python
- Google Gen AI SDK (`google-genai`)
- python-dotenv
- Gemini API

## Project Structure

```text
terminal-ai-assistant/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── main.py
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Enter the project folder

```bash
cd terminal-ai-assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_actual_api_key
```

Never upload your real `.env` file to GitHub.

## How to Run

Run the following command:

```bash
python main.py
```

## Example Interaction

```text
==================================================
WELCOME TO YOUR TERMINAL AI ASSISTANT
==================================================
Ask me anything.
Type 'exit' or 'quit' to stop.

You: What is Python?

Assistant: Python is a programming language used to
build websites, applications, automation tools and AI systems.

Model: gemini-2.5-flash
Tokens used: 45

You: exit

Assistant: Goodbye! Keep learning.
```

*The example answer and token count are illustrative. Actual responses and usage will vary.*

## Security

- Keep your real API key inside `.env`.
- Add `.env` to `.gitignore`.
- Use `.env.example` to show other developers which environment variable they need.
- Never publish your API key in source code or GitHub.

## Future Improvements

- Save conversation history.
- Add multi-turn conversation memory.
- Add streaming responses.
- Add a conversation history command.
- Connect the assistant to a database.
- Add a web interface using FastAPI.

## Author

Built as a Python and AI API learning project.

## Conversation Memory

The assistant supports temporary conversation memory using the Gemini chat session.

This allows it to understand follow-up questions based on earlier messages in the same session.

### Available Commands

| Command | Purpose |
|---|---|
| `exit` | Stop the assistant |
| `quit` | Stop the assistant |
| `/new` | Start a fresh conversation |

### Example

```text
You: What is Python?

Assistant: Python is a programming language.

You: What is it used for?

Assistant: Python is used for web development,
automation, data analysis and artificial intelligence.

You: /new

Assistant: A new conversation has started.
```

**Note:** Conversation memory is temporary. Previous messages are not saved after the program closes. Database storage is a future improvement.