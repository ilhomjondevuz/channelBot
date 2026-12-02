from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


async def checkSubscribeInlineMarkup() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.add(
        InlineKeyboardButton(
            text="Obunani tekshirish",
            callback_data="checkSubscribeInlineButton"
        )
    )
    return builder.as_markup()