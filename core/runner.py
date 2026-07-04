"""Shared polling entrypoints for prod and dev."""

import logging
import sys

from aiogram import Bot, Dispatcher

from core.app import create_bot, create_dispatcher
from core.config import Settings, load_settings

logger = logging.getLogger(__name__)


def setup_logging(*, dev: bool) -> None:
    if dev:
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            stream=sys.stdout,
        )
    else:
        logging.basicConfig(level=logging.INFO)


def validate_token(settings: Settings) -> None:
    if not settings.bot_token:
        raise ValueError("BOT_TOKEN is missing")

    if settings.bot_token == "YOUR_BOT_TOKEN_HERE":
        raise ValueError("Set BOT_TOKEN (or DEV_BOT_TOKEN for local dev)")

    if len(settings.bot_token) < 30:
        raise ValueError("BOT_TOKEN looks invalid (too short)")


def build_app(settings: Settings) -> tuple[Bot, Dispatcher]:
    """
    ЕДИНАЯ точка сборки приложения (bot + dp)
    """
    validate_token(settings)

    bot = create_bot(settings)
    dp = create_dispatcher(settings)

    return bot, dp


async def run_polling(
    settings: Settings | None = None,
    *,
    dev: bool = False,
) -> None:
    settings = settings or load_settings()

    setup_logging(dev=dev)

    bot, dp = build_app(settings)

    logger.info("Бот запущено (dev)" if dev else "Bot started")

    await dp.start_polling(bot)