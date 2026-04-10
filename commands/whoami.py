DESCRIPTION = "Show your Telegram user info"


async def handle(message: dict, bot) -> None:
    user = message["from"]
    lines = [
        f"Name: {user.get('first_name', '')} {user.get('last_name', '')}".strip(),
        f"Username: @{user['username']}" if user.get("username") else "Username: not set",
        f"User ID: {user['id']}",
    ]
    await bot.reply(message, "\n".join(lines))
