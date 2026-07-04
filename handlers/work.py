from core.data import VERTICAL, HORIZONTAL
from aiogram import Router, F
from aiogram.types import CallbackQuery, Message, InlineKeyboardMarkup, InlineKeyboardButton

from keyboards.work import work_menu, categories_menu

router = Router()


@router.message()
async def start_entry(message: Message):
    await message.answer(
        "👋 Головне меню:",
        reply_markup=work_menu()
    )


@router.callback_query(F.data == "work")
async def work(call: CallbackQuery):
    await call.answer()

    await call.message.edit_text(
        "📂 Приклад робіт:\n\nОберіть напрям:",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="📱 Вертикальні", callback_data="vertical")],
            [InlineKeyboardButton(text="🖥 Горизонтальні", callback_data="horizontal")],
            [InlineKeyboardButton(text="🎥 Шоуріл", url="https://www.youtube.com/watch?v=suhJqywZlm8")],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu")]
        ])
    )


@router.callback_query(F.data == "menu")
async def menu(call: CallbackQuery):
    await call.answer()

    await call.message.edit_text(
        "👋 Головне меню:",
        reply_markup=work_menu()
    )


@router.callback_query(F.data == "vertical")
async def vertical(call: CallbackQuery):
    await call.answer()

    await call.message.edit_text(
        "📱 Вертикальні відео:",
        reply_markup=categories_menu(VERTICAL, "v")
    )


@router.callback_query(F.data == "horizontal")
async def horizontal(call: CallbackQuery):
    await call.answer()

    await call.message.edit_text(
        "🖥 Горизонтальні відео:",
        reply_markup=categories_menu(HORIZONTAL, "h")
    )