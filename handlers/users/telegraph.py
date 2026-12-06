from aiogram import F
from aiogram.types import Message

from loader import dp
from utils.misc import photoLink


@dp.message(F.photo)
async def photo(message:Message):
    photo = message.photo[-1]
    link = await photoLink(photo)
    await message.answer(link)