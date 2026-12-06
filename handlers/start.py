from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart

from keyboards.inline import main_menu_kb

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    text = (
        "Привет. Я заточен под две задачи:\n\n"
        "🔥 <b>Знакомства</b>\n"
        "Сильные открывашки, ответы, сторис, флирт, выход на встречу и сообщения после молчания.\n\n"
        "🧠 <b>Поддержка</b>\n"
        "Когда у человека тяжело — помогаю сказать что-то настоящее.\n\n"
        "Выбери режим:"
    )
    await message.answer(text, reply_markup=main_menu_kb())


@router.callback_query(F.data == "back_main")
async def back_to_main(callback: CallbackQuery):
    try:
        await callback.message.edit_text("Главное меню:", reply_markup=main_menu_kb())
    except Exception:
        await callback.message.answer("Главное меню:", reply_markup=main_menu_kb())
    await callback.answer()
