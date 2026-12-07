from aiogram import types
from aiogram.filters import Command
from aiogram.types import FSInputFile

from loader import dp


@dp.message(Command("album"))
async def send_album(message: types.Message):

    album = [
        types.InputMediaPhoto(
            media="https://robocontest.uz/storage/uploads/profile/cQ42nX0BFZruxFsg23YH.jpg",
            caption="Mening albomim 📸"
        ),

        types.InputMediaPhoto(
            media=FSInputFile("/home/ilhomjon/Pictures/my_photo.jpg")
        ),
    ]

    await message.answer_media_group(media=album)