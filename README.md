# example-bot

A Telegram bot built for a Git workshop. Each slash command lives in its
own file — add yours by opening a PR!

## Setup

1. Create a bot via [@BotFather](https://t.me/botfather) on Telegram
2. Copy the token

```bash
cp .env.example .env
# paste your token into .env
```

## Running

```bash
uv run bot.py
```

Or with an env file:

```bash
uv run --env-file .env bot.py
```

## Adding a command

Create a new file in `commands/`:

```python
# commands/yourname.py

DESCRIPTION = "What your command does"


async def handle(message: dict, bot) -> None:
    await bot.reply(message, "your response here")
```

That's it. The bot discovers it automatically at startup.

## Commands

| Command | Description |
|---------|-------------|
| `/start` | Show available commands |
| `/ping` | Check if the bot is alive |
| `/about` | Learn about this bot |


This is going to be my second commit 
Making a change to modify the commit.