# Simple AI Application

An interactive Python application for chatting with OpenAI's AI models. Select from multiple models, customize parameters, and have dynamic conversations with AI.

## Features

- **Multiple Model Support**: Choose from 11 different OpenAI models
  - Reasoning models: gpt-5, gpt-5-mini, gpt-5-nano, o3, o3-mini
  - Non-reasoning models: gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, gpt-4o, gpt-4o-mini, gpt-4
- **Dynamic Configuration**: Change settings anytime during chat
- **Model-Specific Parameters**:
  - Temperature control for non-reasoning models
  - Reasoning effort levels for reasoning models
- **Instructional Messages**: Set system/developer messages to guide AI behavior
- **Conversation History**: Maintains context throughout the session
- **Interactive Commands**: Full control over the chat experience

## Setup

1. **Install dependencies:**
   ```bash
   pip install -e .
   ```

2. **Set up your OpenAI API key:**
   - Create a `.env` file in the project root
   - Add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

3. **Get an OpenAI API key:**
   - Visit [OpenAI API Keys](https://platform.openai.com/api-keys)
   - Create a new API key
   - Add it to your `.env` file

## Usage

Run the application:
```bash
python main.py
```

### Available Commands

| Command | Description |
|---------|-------------|
| `/help` | Show help menu with all commands |
| `/models` | List all available models |
| `/model <name>` | Select a model (e.g., `/model gpt-4o`) |
| `/config` | Show current configuration |
| `/temperature <value>` | Set temperature 0.0-2.0 (non-reasoning models) |
| `/effort <level>` | Set reasoning effort: low/medium/high (reasoning models) |
| `/tokens <number>` | Set max tokens (e.g., `/tokens 1000`) |
| `/instruction <text>` | Set instructional message (system/developer role) |
| `/clear` | Clear instructional message |
| `/reset` | Reset conversation history |
| `/quit` or `/exit` | Exit the application |

### Example Session

```
============================================================
SIMPLE AI APPLICATION
============================================================
Type /help for available commands
Type /quit or /exit to end the session

You: /models
============================================================
AVAILABLE MODELS:
============================================================

REASONING MODELS:
  - gpt-5
  - gpt-5-mini
  - gpt-5-nano
  - o3
  - o3-mini

NON-REASONING MODELS:
  - gpt-4.1
  - gpt-4.1-mini
  - gpt-4.1-nano
  - gpt-4o
  - gpt-4o-mini
  - gpt-4
============================================================

You: /model gpt-4o
✓ Model set to: gpt-4o (non-reasoning)

You: /instruction You are a helpful assistant specialized in programming.
✓ Instructional message set (system role)

You: /temperature 0.3
✓ Temperature set to: 0.3

You: What is Python?
AI: Python is a high-level, interpreted programming language known for its simplicity and readability...

You: /config
============================================================
CURRENT CONFIGURATION:
============================================================
Model: gpt-4o (non-reasoning)
Max Tokens: 500
Temperature: 0.3
System Message: You are a helpful assistant specialized in programming.
Conversation History: 2 messages
============================================================

You: /quit
Goodbye!
```

## Configuration Details

### Reasoning vs Non-Reasoning Models

- **Reasoning Models** use `reasoning_effort` parameter (low/medium/high) and support `developer` role for instructions
- **Non-Reasoning Models** use `temperature` parameter (0.0-2.0) and support `system` role for instructions

### Parameters

- **Temperature** (0.0-2.0): Controls randomness in non-reasoning models
  - Lower values (0.0-0.3): More focused and deterministic
  - Medium values (0.5-0.7): Balanced
  - Higher values (1.0-2.0): More creative and random

- **Reasoning Effort** (low/medium/high): Controls how much computational effort reasoning models use

- **Max Tokens**: Maximum length of the AI response

- **Instructional Message**: Guides the AI's behavior and personality
