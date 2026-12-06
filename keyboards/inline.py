from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from data.templates import TEMPLATES, STYLES


def main_menu_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🔥 Открывашка", callback_data="mode:opener")
    builder.button(text="💬 Ответить", callback_data="mode:reply")
    builder.button(text="📱 Ответ на сторис", callback_data="mode:story")
    builder.button(text="⏳ После молчания", callback_data="mode:silence")
    builder.button(text="😏 Усилить флирт", callback_data="mode:flirt")
    builder.button(text="☕ Подвести к встрече", callback_data="mode:meeting")
    builder.button(text="🧠 Поддержка / Психолог", callback_data="mode:psycho")
    builder.button(text="📚 Шаблоны", callback_data="mode:templates")
    builder.adjust(2)
    return builder.as_markup()


def styles_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for key, name in STYLES.items():
        builder.button(text=name, callback_data=f"style:{key}")
    builder.button(text="« Назад", callback_data="back_main")
    builder.adjust(1)
    return builder.as_markup()


def templates_categories_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for key, data in TEMPLATES.items():
        builder.button(text=data["name"], callback_data=f"template:{key}")
    builder.button(text="« Назад", callback_data="back_main")
    builder.adjust(1)
    return builder.as_markup()


def after_generation_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Другие варианты", callback_data="regen")
    builder.button(text="✏️ Другой стиль", callback_data="change_style")
    builder.button(text="✅ Она ответила", callback_data="feedback:yes")
    builder.button(text="❌ Игнор / отказ", callback_data="feedback:no")
    builder.button(text="🏠 Меню", callback_data="back_main")
    builder.adjust(2)
    return builder.as_markup()


def after_psycho_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Другие варианты", callback_data="regen")
    builder.button(text="🏠 Меню", callback_data="back_main")
    builder.adjust(1)
    return builder.as_markup()
