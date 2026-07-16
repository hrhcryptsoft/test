"""
brain.py - the "semi-AI" part of the app.

THIS IS THE FILE WHERE YOUR OWN AI CODE GOES.

The app (app.py) only needs ONE thing from this file:

    a function called  respond(message)  that takes the user's text
    and returns the AI's reply as a string.

If you built a semi-AI in another Claude session, paste its logic in
here and make sure it's reachable from the respond() function at the
bottom of this file.

The version below is a working rule-based semi-AI so the app runs
out of the box. Replace as much or as little of it as you like.
"""

import datetime
import random
import re

# ---------------------------------------------------------------------------
# Simple memory: things the AI remembers during one conversation.
# ---------------------------------------------------------------------------
memory = {
    "user_name": None,
}

GREETINGS = ["hello", "hi", "hey", "yo", "howdy", "sup"]

FALLBACKS = [
    "Interesting! Tell me more about that.",
    "I'm not sure I understand yet. Can you say that a different way?",
    "Hmm, that's a new one for me. What do you mean exactly?",
    "I don't know about that yet, but I'm listening!",
]

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "I would tell you a UDP joke, but you might not get it.",
    "Why did the computer show up at work late? It had a hard drive!",
]


def try_math(text):
    """If the message looks like simple math (e.g. '2 + 3'), solve it."""
    match = re.fullmatch(r"\s*(-?\d+(?:\.\d+)?)\s*([-+*/x])\s*(-?\d+(?:\.\d+)?)\s*", text)
    if not match:
        return None
    a, op, b = float(match.group(1)), match.group(2), float(match.group(3))
    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op in ("*", "x"):
        result = a * b
    else:
        if b == 0:
            return "I can't divide by zero - nobody can!"
        result = a / b
    # Show whole numbers without a trailing .0
    if result == int(result):
        result = int(result)
    return f"That's {result}."


def respond(message):
    """Take the user's message, return the AI's reply. The app calls this."""
    text = message.strip()
    lower = text.lower()

    if not text:
        return "Say something and I'll do my best to answer!"

    # Remember the user's name: "my name is ..." / "i'm ..."
    name_match = re.search(r"\b(?:my name is|i am|i'm)\s+([a-zA-Z]+)", lower)
    if name_match:
        memory["user_name"] = name_match.group(1).capitalize()
        return f"Nice to meet you, {memory['user_name']}!"

    if "my name" in lower and "?" in text:
        if memory["user_name"]:
            return f"You told me your name is {memory['user_name']}."
        return "You haven't told me your name yet! Try: 'my name is ...'"

    # Greetings
    if any(lower.startswith(g) for g in GREETINGS):
        who = f", {memory['user_name']}" if memory["user_name"] else ""
        return random.choice([f"Hello{who}!", f"Hey there{who}!", f"Hi{who}, how can I help?"])

    if "how are you" in lower:
        return random.choice([
            "I'm running at full speed, thanks for asking!",
            "Pretty good for a bunch of Python code. How are you?",
        ])

    # Time and date
    if "time" in lower and ("what" in lower or "?" in text):
        return "It's " + datetime.datetime.now().strftime("%H:%M") + " right now."
    if "date" in lower or "today" in lower:
        return "Today is " + datetime.date.today().strftime("%A, %B %d, %Y") + "."

    # Jokes
    if "joke" in lower:
        return random.choice(JOKES)

    # Math like "12 * 4"
    math_answer = try_math(text)
    if math_answer:
        return math_answer

    if "your name" in lower or "who are you" in lower:
        return "I'm Semi-AI, a rule-based assistant. Swap out brain.py to make me smarter!"

    if any(word in lower for word in ("bye", "goodbye", "quit", "exit")):
        return "Goodbye! Close the window (or type /quit) whenever you're ready."

    if "help" in lower:
        return (
            "Here's what I can do:\n"
            "- chat (say hi, ask how I am)\n"
            "- remember your name ('my name is ...')\n"
            "- tell the time or date\n"
            "- solve simple math like 7 * 6\n"
            "- tell a joke"
        )

    return random.choice(FALLBACKS)
