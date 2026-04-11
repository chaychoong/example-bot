import asyncio
import importlib
import logging
import os
import pkgutil
from types import ModuleType

import httpx

import commands

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(message)s",
    level=logging.INFO,
)
log = logging.getLogger(__name__)


class Bot:
    def __init__(self, token: str):
        self.client = httpx.AsyncClient(
            base_url=f"https://api.telegram.org/bot{token}",
        )
        self.commands: dict[str, ModuleType] = {}

    async def reply(self, message: dict, text: str) -> None:
        response = await self.client.post(
            "/sendMessage",
            json={"chat_id": message["chat"]["id"], "text": text},
        )
        response.raise_for_status()

    async def send(self, chat_id: int, text: str) -> None:
        response = await self.client.post(
            "/sendMessage",
            json={"chat_id": chat_id, "text": text},
        )
        response.raise_for_status()

    async def handle_whoami(self, message: dict) -> None:
        user = message.get("from", {})
        user_id = user.get("id", "unknown")
        first_name = user.get("first_name", "")
        last_name = user.get("last_name", "")
        username = user.get("username")

        full_name = " ".join(part for part in [first_name, last_name] if part).strip()
        if not full_name:
            full_name = "Unknown"

        username_line = f"@{username}" if username else "No username set"

        await self.reply(
            message,
            f"My Telegram info:\n"
            f"Name: {full_name}\n"
            f"Username: {username_line}\n"
            f"User ID: {user_id}",
        )

    def discover_commands(self) -> None:
        for _finder, name, _ispkg in pkgutil.iter_modules(commands.__path__):
            module = importlib.import_module(f"commands.{name}")
            if hasattr(module, "handle"):
                self.commands[name] = module
                log.info("loaded command: /%s", name)
            else:
                log.warning("skipped commands/%s.py — no handle() function", name)

    async def poll(self) -> None:
        offset = 0
        log.info("polling for updates...")
        while True:
            try:
                response = await self.client.get(
                    "/getUpdates",
                    params={"offset": offset, "timeout": 30},
                    timeout=35,
                )
                response.raise_for_status()
            except Exception:
                log.exception("error fetching updates, retrying...")
                await asyncio.sleep(3)
                continue
            for update in response.json().get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message")
                if not message or "text" not in message:
                    continue
                text = message["text"]
                if not text.startswith("/"):
                    continue
                command_name = text.split()[0].lstrip("/").split("@")[0]
                if command_name == "whoami":
                    try:
                        await self.handle_whoami(message)
                    except Exception:
                        log.exception("error in /whoami")
                    continue
                handler = self.commands.get(command_name)
                if handler is None:
                    continue
                try:
                    await handler.handle(message, self)
                except Exception:
                    log.exception("error in /%s", command_name)


async def main() -> None:
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    bot = Bot(token)
    bot.discover_commands()
    await bot.poll()


if __name__ == "__main__":
    asyncio.run(main())
