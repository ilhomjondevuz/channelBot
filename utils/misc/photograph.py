from io import BytesIO

import aiohttp
from aiogram.types import PhotoSize

from loader import bot
from data.config import IMGBB_API_KEY


async def photoLink(photo: PhotoSize) -> str:
    with await bot.download(photo, destination=BytesIO()) as file:

        form = aiohttp.FormData()
        form.add_field(
            name="image",
            value=file.getvalue(),
            filename="photo.jpg",
            content_type="image/jpeg"
        )

        url = f"https://api.imgbb.com/1/upload?key={IMGBB_API_KEY}"

        async with aiohttp.ClientSession() as session:
            async with session.post(url, data=form) as resp:

                data = await resp.json()
                resp.raise_for_status()

                if not data.get("success"):
                    raise Exception(data)

                return data["data"]["url"]