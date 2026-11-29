"""University Enquiry Chatbot with a Tkinter desktop interface."""

import os
import tkinter as tk
from tkinter import messagebox, scrolledtext

from dotenv import load_dotenv
from groq import Groq


load_dotenv()


def get_bot_response(user_input: str) -> str:
    """Send a user question to the Groq model and return its answer."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "GROQ_API_KEY is not configured. Add it to your .env file."

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful university enquiry chatbot. "
                    "Answer questions clearly, accurately, and briefly."
                ),
            },
            {"role": "user", "content": user_input},
        ],
        temperature=0.7,
        max_tokens=300,
    )
    return response.choices[0].message.content.strip()


def send_message() -> None:
    """Read the input, request a response, and update the chat window."""
    user_input = entry.get().strip()
    if not user_input:
        return

    chat_window.insert(tk.END, f"You: {user_input}\n")
    entry.delete(0, tk.END)
    root.config(cursor="watch")
    root.update_idletasks()

    try:
        bot_response = get_bot_response(user_input)
    except Exception as error:  # Keep the GUI usable if the API request fails.
        bot_response = f"Unable to contact the chatbot service: {error}"
    finally:
        root.config(cursor="")

    chat_window.insert(tk.END, f"Chatbot: {bot_response}\n\n")
    chat_window.yview(tk.END)


root = tk.Tk()
root.title("University Enquiry Chatbot")
root.geometry("700x500")

chat_window = scrolledtext.ScrolledText(
    root, wrap=tk.WORD, width=70, height=22, font=("Arial", 12)
)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

bottom_frame = tk.Frame(root)
bottom_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

entry = tk.Entry(bottom_frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
entry.bind("<Return>", lambda _event: send_message())

send_button = tk.Button(bottom_frame, text="Send", command=send_message, font=("Arial", 12))
send_button.pack(side=tk.RIGHT)

if __name__ == "__main__":
    root.mainloop()
