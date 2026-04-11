DESCRIPTION = "Show how many times each command has been used"


async def handle(message: dict, bot) -> None:
    counts = bot.command_counts
    if not counts:
        await bot.reply(message, "No commands have been used yet.")
        return

    lines = ["Command usage:"]
    for name, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"  /{name} — {count}")
    await bot.reply(message, "\n".join(lines))
