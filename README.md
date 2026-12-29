# Flora – Flower Shop WhatsApp Chatbot 🌸

## About the Project
Flora is an AI-powered WhatsApp chatbot designed for a flower shop. It automatically reads incoming customer messages and generates friendly, natural Hinglish responses.

## Features
- Automatically reads WhatsApp chat messages.
- Generates AI-powered responses using Ollama.
- Helps customers with flower and bouquet enquiries.
- Supports natural English conversations.
- Automatically sends replies through WhatsApp Web.

## Technologies Used
- Python
- PyAutoGUI
- Pyperclip
- Requests
- Ollama
- Qwen 2.5 (1.5B)

## Requirements
- Python installed
- Google Chrome
- WhatsApp Web
- Ollama installed
- Qwen 2.5 (1.5B) model downloaded

## Setup
1. Clone this repository.
2. Install dependencies using:

   `pip install -r requirements.txt`

3. Install Ollama.
4. Download the model:

   `ollama pull qwen2.5:1.5b`

5. Open WhatsApp Web in Chrome and log in.
6. Run the Python script.

## Important Note
This project uses PyAutoGUI for mouse and keyboard automation. It relies on predefined screen coordinates to interact with WhatsApp Web.

- The coordinates are configured for a specific screen resolution and window layout.
- If you use a different screen resolution or arrange Chrome differently, you may need to update the coordinates in the Python script.
- For best results, keep the browser window in the expected position while running the chatbot.


## Disclaimer
This project is created for educational purposes.
