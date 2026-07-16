# Semi-AI Chat App

A small Python app that runs a "semi-AI" chatbot. It opens a chat window
(or falls back to the terminal if no window is available).

## How to run it

1. Install Python 3 from https://www.python.org/downloads/ if you don't have it
   (on Windows, tick **"Add Python to PATH"** during install).
2. Open a terminal / command prompt in this `semi-ai-app` folder.
3. Run:

   ```
   python app.py
   ```

   (On some computers the command is `python3 app.py`.)

That's it - no extra packages needed. A chat window opens; type a message
and press Enter.

## The two files

| File       | What it does                                                              |
|------------|---------------------------------------------------------------------------|
| `app.py`   | The app itself: the chat window and terminal fallback. Rarely needs edits. |
| `brain.py` | The AI's "brain". **Put your own semi-AI code here.**                      |

## Using your own semi-AI code

If you wrote a semi-AI in another Claude session, open `brain.py` and paste
your logic there. The only rule: keep a function called

```python
def respond(message):
    ...
    return "the AI's reply"
```

The app sends every user message to `respond()` and shows whatever string
it returns. Everything else in `brain.py` is yours to change or delete.

## What the built-in semi-AI can do

- Greetings and small talk
- Remembers your name ("my name is Hayden")
- Tells the current time and date
- Solves simple math like `7 * 6`
- Tells jokes ("tell me a joke")
- Type `help` in the chat to see this list in-app
