from aiogram import types
from aiogram.filters import StateFilter
from aiogram.fsm.state import State

from .buildWikipedia import buildWikipedia
from loader import dp


@dp.message(State())
async def bot_echo(message: types.Message):
    answer = await buildWikipedia(str(message.text))

    if 'error' in answer:
        error = answer['error']

        if 'options' in answer:
            options = '\n'.join(answer['options'])
            await message.answer(
                f"Bir nechta sahifa topildi:\n{options}"
            )
            return

        await message.answer(f"Xatolik: {error}")
        return

    await message.answer(
        f"{answer['title']}\n"
        f"{answer['content']}\n\n"
        f"To'liq ma'lumotni bu sahifadan o'qishingiz mumkin!\n"
        f"👉🏻 {answer['url']}"
    )

@dp.callback_query(StateFilter("*"))
async def bot_echo(query: types.CallbackQuery):
    await query.message.edit_text("Xabar o'chirildi")
    await query.answer()