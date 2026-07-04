import logging

from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import CallbackQuery, Message, InlineKeyboardMarkup, InlineKeyboardButton

router = Router()
logger = logging.getLogger(__name__)


def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👨‍💻 Про мене", callback_data="about")],
        [InlineKeyboardButton(text="🎬 Приклад робіт", callback_data="portfolio")],
        [InlineKeyboardButton(text="💰 Ціни", callback_data="prices")],
        [InlineKeyboardButton(text="📩 Як замовити монтаж", callback_data="order")],
    ])


@router.message(CommandStart())
async def start_command(message: Message):
    logger.info(
        "Received /start from user_id=%s",
        message.from_user.id if message.from_user else None,
    )
    await message.answer("👋 Головне меню:", reply_markup=main_menu())


@router.message()
async def start(message: Message):
    logger.info(
        "Received message from user_id=%s text=%r",
        message.from_user.id if message.from_user else None,
        message.text,
    )
    await message.answer("👋 Головне меню:", reply_markup=main_menu())


ABOUT_TEXT = """👨‍💻 Про мене

Я професійно займаюся монтажем відео понад 8 років.
Створюю динамічний та сучасний відеоконтент для різних платформ.

📌 Що я вмію:
• Відео для YouTube
• TikTok відео
• YouTube Shorts
• Instagram Reels
• Рекламні ролики
• Слайд-шоу
• Інтерв'ю

🎬 Додатково:
• підбір музики
• кольорокорекція
• мультикамерний монтаж
• обробка звуку, шумоприглушення
• відео/аудіо ефекти
• графіка, плашки, інфографіка
• кейїнг, ротоскопінг

🛠 Обробка відео:
• clean-up, видалення об'єктів
• трекінг руху
• заміна тексту у відео
• приховування логотипів / даних
• стабілізація відео
• додавання 2D/3D об'єктів
• чистка та покращення аудіо
• розділення музики і голосу
"""


@router.callback_query(F.data == "about")
async def about(call: CallbackQuery):
    await call.answer()

    await call.message.edit_text(
        ABOUT_TEXT,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🎬 Приклад робіт", callback_data="portfolio")],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu")],
        ]),
    )


@router.callback_query(F.data == "portfolio")
async def portfolio(call: CallbackQuery):
    await call.answer()

    text = "🎬 Приклад робіт:\n\nОберіть напрям:"

    await call.message.edit_text(
        text,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="📱 Вертикальні", callback_data="vertical")],
            [InlineKeyboardButton(text="🖥 Горизонтальні", callback_data="horizontal")],
            [InlineKeyboardButton(text="🎥 Шоуріл", url="https://www.youtube.com/watch?v=suhJqywZlm8")],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu")],
        ]),
    )


@router.callback_query(F.data == "prices")
async def prices(call: CallbackQuery):
    await call.answer()

    text = """💰 Ціни:

• Shorts, простий монтаж — від 200 грн
• Горизонтальне відео — від 1$ за хвилину
"""

    await call.message.edit_text(
        text,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="💬 Зв'язатися зі мною", url="https://t.me/MN_videomaker")],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu")],
        ]),
    )


ORDER_TEXT = """📩 Як замовити монтаж:

• надішли вихідні матеріали
• опиши задачу
• додай приклади стилю

Після цього я зв'яжуся з тобою 👇
"""


@router.callback_query(F.data == "order")
async def order(call: CallbackQuery):
    await call.answer()

    await call.message.edit_text(
        ORDER_TEXT,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="💬 Написати мені", url="https://t.me/MN_videomaker")],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu")],
        ]),
    )


@router.callback_query(F.data == "menu")
async def back_to_menu(call: CallbackQuery):
    await call.answer()

    await call.message.edit_text(
        "👋 Головне меню:",
        reply_markup=main_menu(),
    )
