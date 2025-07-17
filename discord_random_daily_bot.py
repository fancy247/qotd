import discord
import asyncio
import json
import random
import os

TOKEN = "YOUR_BOT_TOKEN"  # Replace with your bot token
CHANNEL_ID = 123456789012345678  # Replace with your channel ID

MESSAGES_FILE = "messages.json"
SENT_FILE = "sent_messages.json"

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


def load_messages():
    with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_sent_messages():
    if not os.path.exists(SENT_FILE):
        return []
    with open(SENT_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_sent_messages(sent):
    with open(SENT_FILE, "w", encoding="utf-8") as f:
        json.dump(sent, f, ensure_ascii=False, indent=2)


def get_unsent_messages(messages, sent):
    return [msg for msg in messages if msg not in sent]


async def send_daily_message():
    await client.wait_until_ready()
    channel = client.get_channel(CHANNEL_ID)
    if channel is None:
        print(f"Channel ID {CHANNEL_ID} not found!")
        return
    while not client.is_closed():
        messages = load_messages()
        sent = load_sent_messages()
        unsent = get_unsent_messages(messages, sent)

        if not unsent:
            sent = []
            unsent = messages

        message = random.choice(unsent)
        await channel.send(message)

        sent.append(message)
        save_sent_messages(sent)

        await asyncio.sleep(86400)  # 24 hours


@client.event
async def on_ready():
    print(f"Logged in as {client.user} ({client.user.id})")
    client.loop.create_task(send_daily_message())


if __name__ == "__main__":
    client.run(TOKEN)