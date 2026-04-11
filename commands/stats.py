DESCRIPTION = "Display command usage tracking"

async def handle(message: dict, bot) -> None:
    if not bot.usage:
        await bot.reply(message, "No command usage data available yet. Try using some commands first!")
        return
    
    lines = ["Bot: Command usage:\n"]
    for cmd, count in sorted(bot.usage.items()):
        lines.append(f"  /{cmd}: {count} time{'s' if count != 1 else ''}")
    await bot.reply(message, "\n".join(lines))