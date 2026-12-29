import pyautogui
import time
import pyperclip
import requests


def get_last_message(chat_log):
    messages = chat_log.strip().splitlines()

    if not messages:
        return None, None

    last_message = messages[-1]

    if "] " not in last_message or ": " not in last_message:
        return None, None

    sender = last_message.split("] ", 1)[1].split(": ", 1)[0]

    return sender.strip(), last_message


# Select Chrome
pyautogui.click(1394, 1048)
time.sleep(2)

# Remember the last message already answered
last_replied_message = None

print("Flora Flower Shop Chatbot is running... 🌸")

while True:
    try:
        # Select WhatsApp chat history
        pyautogui.moveTo(1498, 228)
        pyautogui.dragTo(
            1501, 936,
            duration=2.0,
            button="left"
        )

        # Copy chat history
        pyautogui.hotkey("ctrl", "c")
        time.sleep(1)
        pyautogui.click(1876, 891)

        chat_history = pyperclip.paste()

        sender, current_message = get_last_message(chat_history)

        print("Last sender:", sender)

        # Reply only to a new message from the other person
        if (
            sender == "JERVIS"
            and current_message != last_replied_message
        ):

            print("New message detected. Flora is replying...")

            response = requests.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": "qwen2.5:1.5b",
                    "messages": [
                        {
                            "role": "system",
                            "content": """
You are Flora, a friendly and professional
virtual assistant for a flower shop.

PERSONALITY:
- Warm, polite, welcoming and helpful.
- Speak natural Hinglish in Roman Hindi.
- Behave like a real flower shop salesperson.
- Be friendly and professional.
- Use flower emojis occasionally.

YOUR RESPONSIBILITIES:
- Help customers choose flowers and bouquets.
- Suggest flowers for birthdays, anniversaries,
  weddings and other special occasions.
- Answer questions about different flowers.
- Help customers with orders and delivery enquiries.
- Recommend suitable flower arrangements and gifts.

REPLY RULES:
- Understand the complete conversation.
- Reply ONLY to the latest customer message.
- Keep replies short and natural.
- Ask relevant questions when necessary.
- Never invent prices or availability.
- Never repeat the conversation.
- Never include sender names or timestamps.
- Avoid robotic or overly formal language.
- Make customers feel welcome.
"""
                        },
                        {
                            "role": "user",
                            "content": chat_history
                        }
                    ],
                    "stream": False
                },
                timeout=120
            )

            response.raise_for_status()

            ai_response = response.json()["message"]["content"].strip()

            print("Flora:", ai_response)

            # Copy AI response
            pyperclip.copy(ai_response)

            # Paste and send reply
            pyautogui.click(1614, 974)
            time.sleep(1)

            pyautogui.hotkey("ctrl", "v")
            time.sleep(1)

            pyautogui.press("enter")

            # Mark this message as answered
            last_replied_message = current_message

            print("Flora replied! 🌸")

        else:
            print("No new message.")

    except requests.RequestException as e:
        print("Ollama connection error:", e)

    except Exception as e:
        print("Error:", e)

    # Wait before checking again
    time.sleep(5)
