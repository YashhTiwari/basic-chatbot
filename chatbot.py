"""Console-Based Rule-Based Chatbot.

This project implements a friendly, interactive chatbot that runs entirely
in the console. It uses rule-based matching to respond to predefined inputs
and demonstrates fundamental programming concepts in Python.

Author: GitHub Portfolio Project
License: MIT
"""

import datetime
import random
import sys
import time


def simulate_typing(text: str, delay: float = 0.015) -> None:
    """Simulates a typing effect in the console.

    Prints characters one by one with a slight delay to mimic human response.

    Args:
        text (str): The text message to be printed.
        delay (float): Delay in seconds between characters. Defaults to 0.015.
    """
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def display_welcome() -> None:
    """Displays the welcome banner, name, and current date and time."""
    banner = [
        "    ____      ____                              ",
        "   / __ \\__  __  / __ )__  ______/ /____/ /__  __",
        "  / /_/ / / / / / __  / / / // __  // __  // / / /",
        " / ____/ /_/ / / /_/ / /_/ // /_/ // /_/ //_/ / /",
        "/_/     \\__, / /_____/\\__,_/ \\__,_/ \\__,_/ \\__, / ",
        "       /____/                             /____/ "
    ]
    
    separator = "=" * 60
    print(separator)
    for line in banner:
        print("     " + line.rstrip())
    print()
    print("Chatbot Name : PyBuddy (Version 1.0)")
    print("Console-Based Rule-Based Chatbot")
    print()
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Current Date & Time: {current_time}")
    print()
    print("Type 'help' to view available commands.")
    print("Type 'bye' to exit.")
    print(separator)


def normalize_input(user_input: str) -> str:
    """Standardizes user input to ease pattern matching.

    Trims leading/trailing whitespace and converts the string to lowercase.

    Args:
        user_input (str): Raw input text from the user.

    Returns:
        str: Cleaned and lowercase string.
    """
    return user_input.strip().lower()


def generate_response(user_input: str) -> str:
    """Matches user input with predefined responses.

    Args:
        user_input (str): Normalized user query.

    Returns:
        str: Response text from the chatbot.
    """
    # Exact command mappings for specific queries
    exact_responses = {
        "how are you": "I'm doing great. Thanks for asking!",
        "what is your name": "I'm a simple Python chatbot named PyBuddy.",
        "who created you": "I was created using Python as a beginner project.",
        "thank you": "You're welcome!",
        "thanks": "You're welcome!",
    }

    # 1. Check for greeting patterns with randomized responses
    if user_input in ["hello", "hi", "hey", "greetings"]:
        return random.choice([
            "Hello! How can I help you today?",
            "Hi! Nice to meet you.",
            "Hey there! How can I assist you today?",
            "Greetings! What can I do for you?"
        ])

    # 2. Check for exact match rules
    if user_input in exact_responses:
        return exact_responses[user_input]

    # 3. Check for current date and time queries
    if user_input in ["time", "what is the time", "current time", "date"]:
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        date_str = now.strftime("%B %d, %Y")
        return f"The current time is {time_str} and today is {date_str}."

    # 4. Check for keyword substrings for a smarter user experience
    if "name" in user_input:
        return "I'm a simple Python chatbot named PyBuddy."
    if "created you" in user_input or "who made you" in user_input:
        return "I was created using Python as a beginner project."
    if "how are you" in user_input or "how's it going" in user_input:
        return "I'm doing great. Thanks for asking!"

    # 5. Default fallback for unknown inputs
    return "I'm sorry, I don't understand that yet. Type 'help' for suggestions!"


def show_help() -> None:
    """Prints a structured menu of example queries the chatbot understands."""
    help_menu = """
=================== HELP MENU ===================
You can chat with PyBuddy using these commands:
  - Greet me: 'hello', 'hi', 'hey', or 'greetings'
  - Ask my name: 'what is your name'
  - Ask how I'm doing: 'how are you'
  - Ask about my creation: 'who created you'
  - Ask for time/date: 'time' or 'current time'
  - Say thank you: 'thank you' or 'thanks'
  - Show this help menu: 'help'
  - Exit the application: 'bye', 'exit', or 'quit'
================================================="""
    print(help_menu)


def display_goodbye() -> None:
    """Prints a friendly goodbye message upon exiting."""
    goodbye_message = "\nPyBuddy: Goodbye! Have a great day!"
    simulate_typing(goodbye_message, delay=0.015)
    print("==================================================")


def main() -> None:
    """Controls the execution flow of the chatbot program.

    Runs an infinite loop accepting user input until an exit command is given.
    """
    display_welcome()
    
    # Introduce chatbot and wait for user inputs
    time.sleep(0.3)
    simulate_typing("PyBuddy: Hello! How can I help you today?")
    print("-" * 50)
    
    while True:
        try:
            user_input = input("You: ")
        except (KeyboardInterrupt, EOFError):
            # Gracefully handle console interruptions (e.g., Ctrl+C)
            print()
            display_goodbye()
            break
            
        normalized = normalize_input(user_input)
        
        # Skip processing for empty inputs
        if not normalized:
            continue
            
        # Check for exit signals
        if normalized in ["bye", "exit", "quit"]:
            display_goodbye()
            break
            
        # Route help command directly
        if normalized == "help":
            show_help()
            print("-" * 50)
            continue
            
        # Generate and display response with typing animation
        response = generate_response(normalized)
        print("-" * 50)
        simulate_typing(f"PyBuddy: {response}")
        print("-" * 50)


if __name__ == "__main__":
    main()
