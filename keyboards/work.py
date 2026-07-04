from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def work_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📱 Вертикальные", callback_data="vertical")],
        [InlineKeyboardButton(text="🖥 Горизонтальные", callback_data="horizontal")]
    ])


def categories_menu(data: dict, prefix: str):
    buttons = []

    for key, cat in data.items():
        buttons.append([
            InlineKeyboardButton(
                text=cat["title"],
                callback_data=f"{prefix}:{key}"
            )
        ])

    buttons.append([
        InlineKeyboardButton(text="⬅️ Назад", callback_data="portfolio")
    ])

    return InlineKeyboardMarkup(inline_keyboard=buttons)


def videos_back_menu(prefix: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Назад", callback_data=f"back:{prefix}")]
    ])
