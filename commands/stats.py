DESCRIPTION = "Show command usage stats"


async def handle(message: dict, bot) -> None:
    print("stats command called")
    if not bot.stats:
        await bot.reply(message, "No commands have been used yet.")
        return
    lines = []
    for cmd, count in bot.stats.items():
        lines.append(f"/{cmd} - {count}")
    await bot.reply(message, "\n".join(lines))
