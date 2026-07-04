"""Production entrypoint (Railway / local dev compatible)."""

import os
import asyncio

from dotenv import load_dotenv
from aiohttp import web
from aiogram.exceptions import TelegramConflictError, TelegramUnauthorizedError

load_dotenv()

from core.config import load_settings
from core.runner import build_app, setup_logging
from miniapp.routes import register_routes


async def main():
    setup_logging(dev=os.getenv("APP_ENV") != "prod")

    print("Starting bot...")

    # загрузка конфигурации (BOT_TOKEN и т.д.)
    settings = load_settings()

    # bot + dispatcher
    bot, dp = build_app(settings)

    # -------------------------
    # AIOHTTP WEB APP (mini app)
    # -------------------------
    app = web.Application()
    register_routes(app)

    port = int(os.getenv("PORT", os.getenv("HEALTH_PORT", 10000)))

    runner = web.AppRunner(app)
    await runner.setup()

    site = web.TCPSite(runner, host="0.0.0.0", port=port)
    await site.start()

    print(f"🌐 Web server running on port {port}")

    # -------------------------
    # AIogram polling
    # -------------------------
    async def run_bot():
        print("🤖 Bot polling started")
        await bot.delete_webhook(drop_pending_updates=True)

        try:
            await dp.start_polling(bot)
        except TelegramConflictError:
            print(
                "Telegram conflict: another copy of this bot is already polling. "
                "Stop the duplicate deployment/process that uses the same BOT_TOKEN."
            )
            raise
        except TelegramUnauthorizedError:
            print(
                "Telegram unauthorized: BOT_TOKEN is invalid or revoked. "
                "Copy the full token from BotFather into the hosting environment."
            )
            raise

    # запускаем параллельно (бот + web server живут вместе)
    await asyncio.gather(
        run_bot()
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped")
