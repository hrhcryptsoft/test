"""
app.py - the app that runs your semi-AI.

You normally don't need to edit this file. Your AI logic lives in
brain.py; this file just gives it a place to run:

- If your computer has a display, you get a chat WINDOW.
- If not (or tkinter is missing), you get a chat in the TERMINAL.

Run it with:   python app.py
"""

import brain

APP_TITLE = "Semi-AI Chat"
WELCOME = "Semi-AI is ready! Type a message and press Enter. (Type 'help' to see what I can do.)"


def ask_brain(message):
    """Get a reply from brain.py, but never let a bug crash the app."""
    try:
        reply = brain.respond(message)
        if not isinstance(reply, str) or not reply.strip():
            return "(My brain returned an empty answer - check respond() in brain.py.)"
        return reply
    except Exception as error:  # keep chatting even if brain.py has a bug
        return f"(Oops, my brain hit an error: {error!r}. Check brain.py.)"


# ---------------------------------------------------------------------------
# Window mode (tkinter)
# ---------------------------------------------------------------------------
def run_window():
    import tkinter as tk
    from tkinter import scrolledtext

    window = tk.Tk()
    window.title(APP_TITLE)
    window.geometry("520x600")

    chat_log = scrolledtext.ScrolledText(
        window, wrap=tk.WORD, state=tk.DISABLED, font=("Segoe UI", 11), padx=8, pady=8
    )
    chat_log.pack(fill=tk.BOTH, expand=True, padx=8, pady=(8, 4))
    chat_log.tag_configure("you", foreground="#1a6fb0", font=("Segoe UI", 11, "bold"))
    chat_log.tag_configure("ai", foreground="#2e8b57", font=("Segoe UI", 11, "bold"))

    entry_row = tk.Frame(window)
    entry_row.pack(fill=tk.X, padx=8, pady=(4, 8))

    entry = tk.Entry(entry_row, font=("Segoe UI", 11))
    entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4)
    entry.focus_set()

    def add_line(speaker, text, tag):
        chat_log.configure(state=tk.NORMAL)
        chat_log.insert(tk.END, speaker + ": ", tag)
        chat_log.insert(tk.END, text + "\n\n")
        chat_log.configure(state=tk.DISABLED)
        chat_log.see(tk.END)

    def send(_event=None):
        message = entry.get().strip()
        if not message:
            return
        entry.delete(0, tk.END)
        add_line("You", message, "you")
        add_line("AI", ask_brain(message), "ai")

    send_button = tk.Button(entry_row, text="Send", command=send)
    send_button.pack(side=tk.RIGHT, padx=(6, 0))
    entry.bind("<Return>", send)

    add_line("AI", WELCOME, "ai")
    window.mainloop()


# ---------------------------------------------------------------------------
# Terminal mode (fallback when no window is possible)
# ---------------------------------------------------------------------------
def run_terminal():
    print("=" * 50)
    print(APP_TITLE + " (terminal mode)")
    print("Type /quit to exit.")
    print("=" * 50)
    print("AI:", WELCOME)
    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAI: Goodbye!")
            break
        if message.lower() in ("/quit", "/exit"):
            print("AI: Goodbye!")
            break
        if message:
            print("AI:", ask_brain(message))


def main():
    try:
        import tkinter  # noqa: F401  (just checking it exists)
    except ImportError:
        print("(No window support found - starting in terminal mode.)")
        run_terminal()
        return
    try:
        run_window()
    except Exception:
        # No display available (e.g. running on a server) - use the terminal.
        print("(Could not open a window - starting in terminal mode.)")
        run_terminal()


if __name__ == "__main__":
    main()
