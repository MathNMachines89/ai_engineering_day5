import os
from typing import Optional, Any
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Model definitions
MODELS = {
    "reasoning": {
        "gpt-5": "gpt-5",
        "gpt-5-mini": "gpt-5-mini",
        "gpt-5-nano": "gpt-5-nano",
        "o3": "o3",
        "o3-mini": "o3-mini"
    },
    "non-reasoning": {
        "gpt-4.1": "gpt-4.1",
        "gpt-4.1-mini": "gpt-4.1-mini",
        "gpt-4.1-nano": "gpt-4.1-nano",
        "gpt-4o": "gpt-4o",
        "gpt-4o-mini": "gpt-4o-mini",
        "gpt-4": "gpt-4"
    }
}

class ChatConfig:
    """Configuration for the chat session."""
    def __init__(self) -> None:
        self.model = "gpt-4o-mini"
        self.model_type = "non-reasoning"
        self.max_tokens = 500
        self.temperature = 0.7  # For non-reasoning models
        self.reasoning_effort = "medium"  # For reasoning models
        self.instructional_message: Optional[str] = None
        self.conversation_history: list[dict[str, str]] = []
    
    def is_reasoning_model(self) -> bool:
        """Check if current model is a reasoning model."""
        return self.model_type == "reasoning"
    
    def clear_conversation_history(self) -> None:
        """Clear conversation history."""
        self.conversation_history.clear()
    
    def get_messages(self, user_query: str) -> list[dict[str, str]]:
        """Build message list based on configuration."""
        messages: list[dict[str, str]] = []
        
        # Add instructional message if set
        print("="*60)
        print("Constructing instruction message...")
        if self.instructional_message:
            if self.is_reasoning_model():
                messages.append({"role": "developer", "content": self.instructional_message})
            else:
                messages.append({"role": "system", "content": self.instructional_message})
        print(messages)
        print("="*60)
        # Add conversation history
        print("Adding conversation history...")
        messages.extend(self.conversation_history)
        print(messages)
        print("="*60)
        # Add current user query
        messages.append({"role": "user", "content": user_query})
        print(messages)
        print("="*60)
        return messages

def print_help() -> None:
    """Print available commands."""
    print("\n" + "="*60)
    print("AVAILABLE COMMANDS:")
    print("="*60)
    print("/help          - Show this help menu")
    print("/models        - List available models")
    print("/model <name>  - Select a model (e.g., /model gpt-4o)")
    print("/config        - Show current configuration")
    print("/temperature <value>  - Set temperature 0.0-2.0 (non-reasoning)")
    print("/effort <level>       - Set reasoning effort: low/medium/high")
    print("/tokens <number>      - Set max tokens (e.g., /tokens 1000)")
    print("/instruction <text>   - Set instructional message")
    print("/clear         - Clear instructional message")
    print("/reset         - Reset conversation history")
    print("/quit or /exit - Exit the application")
    print("="*60 + "\n")

def print_models() -> None:
    """Print available models."""
    print("\n" + "="*60)
    print("AVAILABLE MODELS:")
    print("="*60)
    print("\nREASONING MODELS:")
    for model_name in MODELS["reasoning"].keys():
        print(f"  - {model_name}")
    print("\nNON-REASONING MODELS:")
    for model_name in MODELS["non-reasoning"].keys():
        print(f"  - {model_name}")
    print("="*60 + "\n")

def print_config(config: ChatConfig) -> None:
    """Print current configuration."""
    print("\n" + "="*60)
    print("CURRENT CONFIGURATION:")
    print("="*60)
    print(f"Model: {config.model} ({config.model_type})")
    print(f"Max Tokens: {config.max_tokens}")
    if config.is_reasoning_model():
        print(f"Reasoning Effort: {config.reasoning_effort}")
    else:
        print(f"Temperature: {config.temperature}")
    if config.instructional_message:
        role = "Developer" if config.is_reasoning_model() else "System"
        print(f"{role} Message: {config.instructional_message}")
    else:
        print("Instructional Message: None")
    print(f"Conversation History: {len(config.conversation_history)} messages")
    print("="*60 + "\n")

def handle_command(command: str, config: ChatConfig) -> bool:
    """
    Handle special commands. Returns True if command was handled, False otherwise.
    """
    parts = command.split(maxsplit=1)
    cmd = parts[0].lower()
    
    if cmd == "/help":
        print_help()
        return True
    
    elif cmd == "/models":
        print_models()
        return True
    
    elif cmd == "/model":
        if len(parts) < 2:
            print("Usage: /model <model_name>")
            return True
        
        model_name = parts[1].strip()
        # Check which category the model belongs to
        if model_name in MODELS["reasoning"]:
            config.model = MODELS["reasoning"][model_name]
            config.model_type = "reasoning"
            print(f"✓ Model set to: {model_name} (reasoning)")
        elif model_name in MODELS["non-reasoning"]:
            config.model = MODELS["non-reasoning"][model_name]
            config.model_type = "non-reasoning"
            print(f"✓ Model set to: {model_name} (non-reasoning)")
        else:
            print(f"✗ Unknown model: {model_name}. Use /models to see available models.")
        return True
    
    elif cmd == "/config":
        print_config(config)
        return True
    
    elif cmd == "/temperature":
        if len(parts) < 2:
            print("Usage: /temperature <value> (0.0-2.0)")
            return True
        try:
            temp = float(parts[1])
            if 0.0 <= temp <= 2.0:
                config.temperature = temp
                print(f"✓ Temperature set to: {temp}")
            else:
                print("✗ Temperature must be between 0.0 and 2.0")
        except ValueError:
            print("✗ Invalid temperature value")
        return True
    
    elif cmd == "/effort":
        if len(parts) < 2:
            print("Usage: /effort <low|medium|high>")
            return True
        effort = parts[1].strip().lower()
        if effort in ["low", "medium", "high"]:
            config.reasoning_effort = effort
            print(f"✓ Reasoning effort set to: {effort}")
        else:
            print("✗ Reasoning effort must be: low, medium, or high")
        return True
    
    elif cmd == "/tokens":
        if len(parts) < 2:
            print("Usage: /tokens <number>")
            return True
        try:
            tokens = int(parts[1])
            if tokens > 0:
                config.max_tokens = tokens
                print(f"✓ Max tokens set to: {tokens}")
            else:
                print("✗ Max tokens must be greater than 0")
        except ValueError:
            print("✗ Invalid token value")
        return True
    
    elif cmd == "/instruction":
        if len(parts) < 2:
            print("Usage: /instruction <text>")
            return True
        config.instructional_message = parts[1].strip()
        role = "developer" if config.is_reasoning_model() else "system"
        print(f"✓ Instructional message set ({role} role)")
        return True
    
    elif cmd == "/clear":
        config.instructional_message = None
        print("✓ Instructional message cleared")
        return True
    
    elif cmd == "/reset":
        config.clear_conversation_history()
        print("✓ Conversation history reset")
        return True
    
    elif cmd in ["/quit", "/exit"]:
        return True
    
    return False

def get_ai_response(client: OpenAI, config: ChatConfig, user_query: str) -> str:
    """
    Send user query to OpenAI API and return the response.
    """
    try:
        messages = config.get_messages(user_query)
        
        # Build API call parameters
        api_params: dict[str, Any] = {
            "model": config.model,
            "messages": messages
        }
        
        # Add model-specific parameters
        if config.is_reasoning_model():
            # Reasoning models use max_completion_tokens and reasoning_effort
            api_params["max_completion_tokens"] = config.max_tokens
            api_params["reasoning_effort"] = config.reasoning_effort
        else:
            # Non-reasoning models use max_tokens and temperature
            api_params["max_tokens"] = config.max_tokens
            api_params["temperature"] = config.temperature
        
        # Make API call to OpenAI
        response = client.chat.completions.create(**api_params)
        
        # Extract response content
        ai_message_content = response.choices[0].message.content
        
        # Handle potential None response
        if ai_message_content is None:
            ai_message_str = ""
        else:
            ai_message_str = ai_message_content
        
        # Update conversation history
        config.conversation_history.append({"role": "user", "content": user_query})
        config.conversation_history.append({"role": "assistant", "content": ai_message_str})
        
        return ai_message_str
        
    except Exception as e:
        return f"Error: {str(e)}"

def main() -> None:
    """
    Main application loop for the AI chatbot.
    """
    print("="*60)
    print("SIMPLE AI APPLICATION")
    print("="*60)
    print("Type /help for available commands")
    print("Type /quit or /exit to end the session\n")
    
    # Check if API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not found in environment variables.")
        print("Please create a .env file with your OpenAI API key:")
        print("OPENAI_API_KEY=your_api_key_here")
        return
    
    # Initialize OpenAI client
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Initialize configuration
    config = ChatConfig()
    
    while True:
        # Get user input
        user_input = input("You: ").strip()
        
        # Skip empty input
        if not user_input:
            continue
        
        # Check for quit command
        if user_input.lower() in ['quit', 'exit', '/quit', '/exit']:
            print("Goodbye!")
            break
        
        # Handle commands
        if user_input.startswith('/'):
            handle_command(user_input, config)
            continue
        
        # Get AI response
        print("AI: ", end="", flush=True)
        ai_response = get_ai_response(client, config, user_input)
        print(ai_response)
        print()

if __name__ == "__main__":
    main()
