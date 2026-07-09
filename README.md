# PyBuddy: Console-Based Rule-Based Chatbot

A professional, beginner-friendly console chatbot developed using Python. This project is structured according to clean coding standards (PEP 8) and is ready for inclusion in GitHub portfolios or internship applications.

---

## Description

**PyBuddy** is an interactive, rule-based chatbot designed to run directly within the operating system's terminal. It employs string manipulation, conditional control flows, and dictionary mapping to interpret user input and generate appropriate responses. It serves as an excellent demonstration of foundational Python concepts, software modularity, and human-computer interface design in a text-based environment.

---

## Features

- **Welcome Screen:** Features a clean ASCII art banner, the chatbot's name, version, and the current system date and time.
- **Simulated Typing Effect:** Imitates human typing using minor character printing delays for a more organic conversational feel.
- **Randomized Greetings:** Uses Python’s `random` module to choose from a selection of responses, making interactions feel dynamic.
- **Predefined Response Mapping:** Handles common queries such as name, creator, mood, and thank-yous.
- **Dynamic Time & Date:** Responds to requests for the current time or date by fetching real-time system details.
- **Input Normalization:** Trims whitespace and handles queries case-insensitively, preventing broken responses due to user typing variances.
- **Robust Exception Handling:** Gracefully handles unexpected exits like `Ctrl+C` or `Ctrl+D` without throwing raw python errors.
- **Interactive Help Menu:** Lists valid interaction queries in a clean, visual format.
- **Conversation Separators:** Uses visual division lines to keep user prompts and bot responses separate and legible.

---

## Project Structure

```text
Basic-Chatbot/
│── chatbot.py       # Main executable containing the application logic
│── README.md        # Comprehensive project documentation
│── LICENSE          # MIT open-source license
└── .gitignore       # Git exclusion rules for Python development
```

---

## Technologies Used

- **Python 3.x** (Standard Library only; no external package dependencies)
  - `sys`, `time` (for stdout flush and character print delays)
  - `random` (for response variability)
  - `datetime` (for dynamic timestamp generation)

---

## Python Concepts Demonstrated

- **Functions:** Modularity through clear, specialized functions with complete type hints and PEP 257 docstrings.
- **Control Flow:** Implementation of conditional loops (`while True`) and decision structures (`if`, `elif`, `else`).
- **Dictionaries:** Key-value mappings for rapid response fetching.
- **String Manipulation:** Normalization of text inputs using standard string methods (`strip()`, `lower()`).
- **I/O Operations:** Interactive input collection and formatted console outputs.
- **Standard Libraries:** Working with core modules to achieve advanced terminal styling and temporal controls.

---

## Installation

Ensure you have Python 3 installed on your system. You can verify this by running:

```bash
python --version
```

Clone or download this repository to your local machine.

---

## How to Run

Navigate to the project directory in your terminal and run the main script:

```bash
python chatbot.py
```

---

## Sample Conversation

```text
==================================================
         ____      ____
        / __ \__  __  / __ )__  ______/ /____/ /__  __
       / /_/ / / / / / __  / / / // __  // __  // / / /
      / ____/ /_/ / / /_/ / /_/ // /_/ // /_/ //_/ / /
     /_/     \__, / /_____/\__,_/ \__,_/ \__,_/ \__, /
            /____/                             /____/                  
==================================================

Chatbot Name: PyBuddy (Version 1.0)
Current Date & Time: 2026-07-09 11:22:22
Type 'help' to see available commands or 'bye' to exit.
==================================================
PyBuddy: Hello! How can I help you today?
--------------------------------------------------
You: hello
--------------------------------------------------
PyBuddy: Hi! Nice to meet you.
--------------------------------------------------
You: what is your name
--------------------------------------------------
PyBuddy: I'm a simple Python chatbot named PyBuddy.
--------------------------------------------------
You: who created you
--------------------------------------------------
PyBuddy: I was created using Python as a beginner project.
--------------------------------------------------
You: time
--------------------------------------------------
PyBuddy: The current time is 11:22 AM and today is July 09, 2026.
--------------------------------------------------
You: help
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
=================================================
--------------------------------------------------
You: thank you
--------------------------------------------------
PyBuddy: You're welcome!
--------------------------------------------------
You: random question?
--------------------------------------------------
PyBuddy: I'm sorry, I don't understand that yet. Type 'help' for suggestions!
--------------------------------------------------
You: bye

PyBuddy: Goodbye! Have a great day!
==================================================
```

---

## Future Improvements

- **Natural Language Processing (NLP):** Integrate standard text processing libraries (such as `nltk` or `spaCy`) to handle typos and process sentences semantically rather than relying on strict rules.
- **Voice Input/Output:** Add speech-to-text and text-to-speech functionality using Python modules like `speech_recognition` and `pyttsx3`.
- **Graphical User Interface (GUI):** Build a standalone desktop layout using Python's standard `tkinter` package.
- **Integration with AI APIs:** Connect the chatbot with robust large language model APIs (e.g., Gemini or OpenAI APIs) for open-domain dialogues.
- **Database-Backed Conversation History:** Log and fetch previous chat contexts using `sqlite3`.
- **Multiple Conversation Modes:** Support dynamic mode switches (e.g., Q&A Mode, Trivia Mode, Story Mode).

---

## Learning Outcomes

By building or inspecting this codebase, developers can grasp:
1. The importance of code separation into distinct, single-purpose functions.
2. Standard user experience design in a command-line interface.
3. How to process raw user inputs defensively to avoid software errors.
4. Structuring a repository with professional standard files (`LICENSE`, `.gitignore`, `README.md`).

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for more information.
