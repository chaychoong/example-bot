DESCRIPTION = "Show how many times each command has been used"


async def handle(message: dict, bot) -> None:
    lines = ["Command usage:\n"]
    for cmd, count in sorted(bot.stats.items()):
        lines.append(f"  /{cmd} — {count}")
    if len(lines) == 1:
        await bot.reply(message, "No commands have been used yet.")
        return
    await bot.reply(message, "\n".join(lines))
