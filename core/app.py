from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from core.config import Settings

# 👇 routers импортируем ТУТ
from handlers.menu import router as menu_router
from handlers.work import router as work_router
from handlers.callback import router as callback_router


def create_bot(settings: Settings) -> Bot:
    return Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(
            parse_mode=ParseMode.HTML if settings.use_html_parse_mode else None
        ),
    )


def create_dispatcher(settings: Settings) -> Dispatcher:
    dp = Dispatcher()

    # 👇 ПОДКЛЮЧЕНИЕ ТОЛЬКО ЗДЕСЬ
    dp.include_router(menu_router)
    dp.include_router(work_router)
    dp.include_router(callback_router)

    return dp