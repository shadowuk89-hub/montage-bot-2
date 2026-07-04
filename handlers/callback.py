from aiogram import Router, F
from aiogram.types import CallbackQuery

from core.data import HORIZONTAL, VERTICAL, find_category, add_thumbnails
from keyboards.work import categories_menu, videos_back_menu

router = Router()

SYSTEM_BUTTONS = {
    "main", "about", "works", "order",
    "prices", "vertical", "horizontal",
    "showreel", "back_main", "back_works",
}


@router.callback_query(F.data.in_({"back:v", "back:h"}))
async def back_to_categories(callback: CallbackQuery):
    data = callback.data

    await callback.answer()

    if data == "back:v":
        await callback.message.edit_text(
            "📱 Вертикальні відео:",
            reply_markup=categories_menu(VERTICAL, "v")
        )
        return

    await callback.message.edit_text(
        "🖥 Горизонтальні відео:",
        reply_markup=categories_menu(HORIZONTAL, "h")
    )


@router.callback_query(F.data.contains(":"))
async def category_handler(callback: CallbackQuery):
    data = callback.data

    await callback.answer()

    # ❌ игнор системных кнопок
    if data in SYSTEM_BUTTONS:
        return

    # =========================
    # 🔥 FIX: убираем v: / h:
    # =========================
    if ":" in data:
        prefix, key = data.split(":", 1)
    else:
        prefix = ""
        key = data

    # =========================
    # ищем категорию
    # =========================
    result = find_category(key)

    if not result or not result.get("videos"):
        await callback.message.answer("Видео не знайдено 😢")
        return

    result = add_thumbnails(result)

    videos = result["videos"]

    # =========================
    # 🔥 ОТПРАВКА ВСЕХ ПРЕВЬЮ
    # =========================
    for video in videos:
        thumb = video.get("thumbnail")
        url = video.get("url")
        title = video.get("title")

        if not thumb:
            continue

        await callback.message.answer_photo(
            photo=thumb,
            caption=f"🎬 {title}\n{url}"
        )
    await callback.message.answer(
        "⬅️ Назад до підкатегорій",
        reply_markup=videos_back_menu(prefix)
    )
