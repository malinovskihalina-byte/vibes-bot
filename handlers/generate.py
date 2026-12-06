from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from keyboards.inline import (
    styles_kb, templates_categories_kb,
    after_generation_kb, after_psycho_kb, main_menu_kb
)
from data.templates import TEMPLATES, STYLES
from utils.prompts import (
    DATING_SYSTEM_PROMPT, build_dating_prompt,
    PSYCHOLOGIST_SYSTEM_PROMPT, build_psychologist_prompt
)
from utils.yandex_gpt import generate_with_yandex
from utils.fallback import generate_fallback
import logging

logger = logging.getLogger(__name__)
router = Router()


class GenerateState(StatesGroup):
    waiting_for_context = State()
    waiting_for_psycho_context = State()


MODE_TEXTS = {
    "opener": "Пришли описание анкеты / что бросилось в глаза / интересную деталь.\n\nЧем конкретнее — тем сильнее сообщение.",
    "reply": "Пришли её последнее сообщение (можно с куском переписки).\nМожешь добавить, какой эффект хочешь.",
    "story": "Опиши, что было на сторис, или просто скинь текст/описание.",
    "silence": "Можешь кратко написать, сколько она не отвечает и на какой стадии был диалог (необязательно).",
    "flirt": "Пришли последние сообщения или опиши, на каком уровне сейчас общение.",
    "meeting": "Кратко опиши стадию диалога и что уже обсуждали.",
}


@router.callback_query(F.data.startswith("mode:"))
async def choose_mode(callback: CallbackQuery, state: FSMContext):
    mode = callback.data.split(":")[1]
    await state.update_data(mode=mode)

    if mode == "templates":
        await callback.message.edit_text("Выбери категорию:", reply_markup=templates_categories_kb())
        await callback.answer()
        return

    if mode == "psycho":
        text = (
            "🧠 <b>Режим поддержки</b>\n\n"
            "Опиши ситуацию:\n"
            "• Что случилось\n"
            "• Что человек чувствует\n"
            "• Для кого сообщение\n\n"
            "<i>Это поддержка, а не терапия. В кризисных случаях — к специалисту.</i>"
        )
        await callback.message.edit_text(text)
        await state.set_state(GenerateState.waiting_for_psycho_context)
        await callback.answer()
        return

    await callback.message.edit_text("Выбери стиль:", reply_markup=styles_kb())
    await callback.answer()


@router.callback_query(F.data.startswith("style:"))
async def choose_style(callback: CallbackQuery, state: FSMContext):
    style = callback.data.split(":")[1]
    await state.update_data(style=style)
    data = await state.get_data()
    mode = data.get("mode", "opener")
    await callback.message.edit_text(MODE_TEXTS.get(mode, "Пришли контекст:"))
    await state.set_state(GenerateState.waiting_for_context)
    await callback.answer()


@router.callback_query(F.data.startswith("template:"))
async def show_templates(callback: CallbackQuery):
    key = callback.data.split(":")[1]
    category = TEMPLATES.get(key)
    if not category:
        await callback.answer("Не найдено", show_alert=True)
        return
    text = f"<b>{category['name']}</b>\n\n"
    for i, t in enumerate(category["templates"], 1):
        text += f"{i}. {t}\n\n"
    await callback.message.edit_text(text, reply_markup=templates_categories_kb())
    await callback.answer()


@router.message(GenerateState.waiting_for_context)
async def process_dating_context(message: Message, state: FSMContext):
    context = (message.text or "").strip()
    if len(context) < 2:
        await message.answer("Пришли хотя бы немного контекста.")
        return
    data = await state.get_data()
    mode = data.get("mode", "opener")
    style = data.get("style", "ironic")
    wait_msg = await message.answer("Генерирую сильные варианты... ⏳")
    user_prompt = build_dating_prompt(mode, style, context)
    ai_text = await generate_with_yandex(DATING_SYSTEM_PROMPT, user_prompt, temperature=0.78)
    if ai_text and "Вариант" in ai_text:
        final = f"<b>{STYLES.get(style, style)}</b> · {mode}\n\n{ai_text}"
        await wait_msg.edit_text(final, reply_markup=after_generation_kb())
    else:
        variants = generate_fallback(mode, style, context)
        text = f"<b>{STYLES.get(style, style)}</b> · {mode}\n\n"
        for i, v in enumerate(variants, 1):
            text += f"<b>Вариант {i}:</b>\n{v}\n\n"
        await wait_msg.edit_text(text, reply_markup=after_generation_kb())
    await state.clear()


@router.message(GenerateState.waiting_for_psycho_context)
async def process_psycho_context(message: Message, state: FSMContext):
    context = (message.text or "").strip()
    if len(context) < 8:
        await message.answer("Опиши ситуацию чуть подробнее.")
        return
    wait_msg = await message.answer("Формулирую... ⏳")
    user_prompt = build_psychologist_prompt(context)
    ai_text = await generate_with_yandex(PSYCHOLOGIST_SYSTEM_PROMPT, user_prompt, temperature=0.5)
    if ai_text and "Вариант" in ai_text:
        final = f"🧠 <b>Поддержка</b>\n\n{ai_text}\n\n<i>Помни: это не терапия.</i>"
        await wait_msg.edit_text(final, reply_markup=after_psycho_kb())
    else:
        variants = generate_fallback("psycho", "", context)
        text = "🧠 <b>Поддержка</b>\n\n"
        for i, v in enumerate(variants, 1):
            text += f"<b>Вариант {i}:</b>\n{v}\n\n"
        await wait_msg.edit_text(text, reply_markup=after_psycho_kb())
    await state.clear()


@router.callback_query(F.data == "regen")
async def regenerate(callback: CallbackQuery):
    await callback.message.edit_text(
        "Выбери режим заново, чтобы получить новые варианты.",
        reply_markup=main_menu_kb()
    )
    await callback.answer()


@router.callback_query(F.data == "change_style")
async def change_style_handler(callback: CallbackQuery):
    await callback.message.edit_text("Выбери стиль:", reply_markup=styles_kb())
    await callback.answer()


@router.callback_query(F.data.startswith("feedback:"))
async def feedback_handler(callback: CallbackQuery):
    result = callback.data.split(":")[1]
    if result == "yes":
        await callback.answer("Записал: ответила 👍", show_alert=False)
        await callback.message.reply("Отлично. Продолжаем в том же духе.")
    else:
        await callback.answer("Записал: игнор/отказ", show_alert=False)
        await callback.message.reply("Понял. В следующий раз попробуем другой подход.")
