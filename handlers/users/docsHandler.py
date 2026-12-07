from pathlib import Path

from aiogram import F, types

from loader import dp, bot


# Loyiha asosiy papkasi
BASE_DIR = Path(__file__).resolve().parents[2]

# Media papkalari
MEDIA_DIR = BASE_DIR / "media"
PHOTOS_DIR = MEDIA_DIR / "photos"
VIDEOS_DIR = MEDIA_DIR / "videos"
FILES_DIR = MEDIA_DIR / "files"

# Papkalarni avtomatik yaratish
for directory in (PHOTOS_DIR, VIDEOS_DIR, FILES_DIR):
    directory.mkdir(parents=True, exist_ok=True)


# TEXT
@dp.message(F.text)
async def messageHandler(message: types.Message):
    await message.reply("Siz text yubordingiz")


# DOCUMENT
@dp.message(F.document)
async def documentHandler(message: types.Message):
    doc = message.document

    # Fayl nomini xavfsiz olish
    filename = Path(doc.file_name or "document").name

    # Bir xil nomli fayllar ustiga yozilmasligi uchun file_id qo‘shamiz
    destination = FILES_DIR / f"{doc.file_id}_{filename}"

    await bot.download(doc, destination=destination)

    await message.reply(
        f"Siz file yubordingiz!\n"
        f"Filename: {filename}\n"
        f"Size: {doc.file_size} bytes\n"
        f"Content type: {message.content_type}\n"
        f"Saqlangan joy: {destination}"
    )


# VIDEO
@dp.message(F.video)
async def videoHandler(message: types.Message):
    video = message.video

    filename = Path(video.file_name or "video.mp4").name
    destination = VIDEOS_DIR / f"{video.file_id}_{filename}"

    await bot.download(video, destination=destination)

    await message.reply(
        f"Siz video yubordingiz!\n"
        f"File ID: {video.file_id}\n"
        f"Size: {video.file_size} bytes\n"
        f"Saqlangan joy: {destination}"
    )


# PHOTO
@dp.message(F.photo)
async def photoHandler(message: types.Message):
    photo = message.photo[-1]

    filename = f"{photo.file_id}.jpg"
    destination = PHOTOS_DIR / filename

    await bot.download(photo, destination=destination)

    await message.reply(
        f"Siz rasm yubordingiz!\n"
        f"File ID: {photo.file_id}\n"
        f"Size: {photo.file_size} bytes\n"
        f"Saqlangan joy: {destination}"
    )


# BOSHQA XABARLAR
@dp.message(F.ANY)
async def anyMessageHandler(message: types.Message):
    await message.reply(
        f"ANY yubordingiz!\n"
        f"Content type: {message.content_type}"
    )