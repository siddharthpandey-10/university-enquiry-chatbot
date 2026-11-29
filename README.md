# University Enquiry Chatbot

A Python desktop chatbot with a Tkinter graphical user interface. The application uses the Groq API and a Llama language model to answer university-related questions in a conversational interface.

## Features

- Desktop GUI built with Tkinter.
- Scrollable conversation window.
- User input field and Send button.
- AI-generated answers through the Groq API.
- University enquiry-focused system instruction.
- API key loaded securely from an environment variable.

## Technologies Used

- Python
- Tkinter
- Groq API
- Llama 3.1 8B Instant model

## Setup

1. Install Python 3.9 or newer.

2. Install the dependency:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your Groq API key.

4. Run the application:

   ```bash
   python app.py
   ```

## Security

Do not upload API keys, passwords, or `.env` files to GitHub. The repository includes `.gitignore` and `.env.example` for safe configuration.

## Future Improvements

- Add university-specific FAQs and a local knowledge base.
- Add conversation history export.
- Improve error handling and loading indicators.
- Add speech input and output.
- Deploy a web version of the chatbot.
