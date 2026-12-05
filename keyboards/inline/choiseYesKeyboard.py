from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


async def chooseYes() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.add(
        InlineKeyboardButton(
            text="Yes",
            callback_data="yes"
        ),
        InlineKeyboardButton(
            text="No",
            callback_data="no"
        )
    )

    return builder.as_markup()


async def confirmPost() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.add(
        InlineKeyboardButton(
            text="Tasdiqlash",
            callback_data="confirm"
        ),
        InlineKeyboardButton(
            text="Bekor qilish",
            callback_data="cancel"
        )
    )

    return builder.as_markup()