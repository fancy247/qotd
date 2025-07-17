# Discord Daily Random Message Bot

This is a Python-based Discord bot that sends a **random, non-repeating message** to a specified channel every 24 hours.

## Features

- Sends a random message from a custom message bank.
- Ensures each message is sent only once until all have been used, then resets.
- Easy to customize the message list.
- No third-party APIs required—completely free to run.

## Setup Instructions

### 1. Create Your Discord Bot

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications).
2. Create a new application and add a bot to it.
3. Copy the bot token.
4. Invite the bot to your server with at least the **Send Messages** permission.

### 2. Clone This Repository

```sh
git clone https://github.com/yourusername/discord-daily-random-message-bot.git
cd discord-daily-random-message-bot
```

### 3. Install Dependencies

This bot uses [discord.py](https://discordpy.readthedocs.io/en/stable/).

```sh
pip install discord.py
```

### 4. Configure Your Bot

- Open `discord_random_daily_bot.py`.
- Replace `YOUR_BOT_TOKEN` with your bot token.
- Replace `CHANNEL_ID` with the numeric channel ID where messages should be sent.
  - To get a channel ID, enable Developer Mode in Discord, right-click the channel, and select "Copy ID".

### 5. Add Your Messages

- Edit `messages.json` to include the questions or messages you want the bot to send.
- Each message must be a string in the JSON array.

Example:
```json
[
    "What's the most controversial food opinion you have?",
    "If you could ban one trend forever, what would it be?",
    "What popular game do you think is trash?"
]
```

### 6. Run the Bot

```sh
python discord_random_daily_bot.py
```

The bot will send a random, non-repeating message every 24 hours to your specified channel.

## How It Works

- The bot uses `message_manager.py` to handle message selection.
- It keeps track of which messages have been sent in `sent_messages.json`.
- When all messages have been used, it resets and starts over without immediate repeats.

## Customization

- **Change the message interval:**  
  Edit the `await asyncio.sleep(86400)` line in `discord_random_daily_bot.py` (time is in seconds).
- **Change messages:**  
  Edit `messages.json`.
- **Reset sent messages:**  
  Delete `sent_messages.json` to start fresh.

## Free Hosting Options

If you want the bot to run 24/7 without keeping your computer on, try one of these **free Discord bot hosting services**:

- [Zluqe](https://zluqe.org/) – Free Discord bot hosting with reliable uptime and easy setup.
- [FPS.ms](https://fps.ms/free-discord-bot-hosting/) – Always Free plan for Discord bots, supports Python, no credit card required. -- Probably the best one
- [Bot-Hosting.net](https://bot-hosting.net/) – Free, online 24/7 Discord bot hosting with powerful machines and quick setup.

These platforms are designed specifically for Discord bots and offer free plans with persistent hosting.

## Troubleshooting

- **Bot not sending messages?**
  - Double-check your bot token and channel ID.
  - Make sure the bot has permission to send messages in the target channel.
  - Check that `messages.json` is properly formatted.

## License

MIT License

---

Made with ❤️ for Discord automation.