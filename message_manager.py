import random
import json
import os

MESSAGES_FILE = "messages.json"
STATE_FILE = "sent_messages.json"

def load_messages():
    with open(MESSAGES_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            return set(json.load(f))
    return set()

def save_state(sent):
    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(list(sent), f)

def get_next_message():
    messages = load_messages()
    sent = load_state()
    available = [m for m in messages if m not in sent]
    if not available:
        sent = set()
        available = messages[:]
    message = random.choice(available)
    sent.add(message)
    save_state(sent)
    return message