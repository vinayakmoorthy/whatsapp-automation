import requests
import os

TOKEN = os.getenv("TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_ID")
TO = os.getenv("TO")

url = f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"

payload = {
    "messaging_product": "whatsapp",
    "to": TO,
    "type": "interactive",
    "interactive": {
        "type": "button",
        "body": {
            "text": "🌞 Good Morning!\nHere is today’s poll:\n\nHow are you feeling today?"
        },
        "action": {
            "buttons": [
                {"type": "reply", "reply": {"id": "good", "title": "Good 😊"}},
                {"type": "reply", "reply": {"id": "ok", "title": "Okay 🙂"}},
                {"type": "reply", "reply": {"id": "bad", "title": "Not good 😔"}}
            ]
        }
    }
}

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print("Status:", response.status_code)
print("Response:", response.text)
