import os
from pathlib import Path
from io import BytesIO

from aiogram import F, types

from loader import dp, bot


@dp.message(F.text)
async def messageHandler(message: types.Message):
    await message.reply(f"Siz text yubordingiz")

@dp.message(F.document)
async def documentHandler(message: types.Message):
    # file'ni papkada, ya'ni kompyuter xotirasiga yuklab olish
    # BASE_DIR = Path(__file__).resolve().parent.parent.parent
    # os.makedirs(f'{BASE_DIR}/files', exist_ok=True)
    # doc = message.document
    # await bot.download(doc, f"files/{doc.file_name}")
    # await message.reply(f"Siz file yubordingiz\nFile id: {doc.file_id}")
    # bytes'da operative xotiraga yuklash
    file = BytesIO()
    await bot.download(message.document, destination=file)
    binaryData = file.getvalue()
    await message.reply(f"RAM'ga yuklandi\n"
                        f"Filename: {message.document.file_name}\n"
                        f"Size: {len(binaryData)}\n"
                        f"Content type: {message.content_type}")

@dp.message(F.video)
async def videoHandler(message: types.Message):
    # BASE_DIR = Path(__file__).resolve().parents[2]
    # os.makedirs(f"{BASE_DIR}/videos", exist_ok=True)
    # await bot.download(message.video, destination=BASE_DIR/'videos')
    await message.answer(f"Siz video yubordingiz\nMa'lumotlar: {message.video.file_id}\nContent type: {message.content_type}")

@dp.message(F.photo)
async def photoHandler(message: types.Message):
    BASE_DIR = Path(__file__).resolve().parents[2]
    os.makedirs(f"{BASE_DIR}/photos", exist_ok=True)
    await bot.download(message.photo[-1], destination=f"{BASE_DIR}/photos/{message.photo[-1].file_id}")
    await message.reply(f"Rasm yubordingiz: {message.photo[-1].file_id}\n{message.photo[-1].file_size}\nContent type: {message.content_type}")

@dp.message(F.ANY)
async def anyMessageHandler(message: types.Message):
    await message.reply(f"ANY yubordingiz: {message.text}\nContent type: {message.content_type}")