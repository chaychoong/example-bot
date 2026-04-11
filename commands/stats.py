DESCRIPTION = "Show command usage statistics"


async def handle(message: dict, bot) -> None:
    usage = getattr(bot, "command_usage", {})
    if not usage:
        await bot.reply(message, "No command usage yet.")
        return

    lines = ["Command usage:"]
    for name, count in sorted(usage.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"/{name}: {count}")

    await bot.reply(message, "\n".join(lines))
