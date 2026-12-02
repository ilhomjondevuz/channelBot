from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from loader import bot
from data.config import CHANNELS


class SubscribeMiddleware(BaseMiddleware):  # yaxshilab ko'rib chiqdik!
    async def __call__(self, handler, event, data):

        # Message yoki CallbackQuery aniqlash
        if isinstance(event, Message):
            if event.text in ['/start', '/help']:
                return await handler(event, data)
            obj = event
            user_id = obj.from_user.id
        elif isinstance(event, CallbackQuery):
            obj = event
            user_id = obj.from_user.id
        else:
            return await handler(event, data)

        for channel in CHANNELS:
            try:
                chat = await bot.get_chat(channel)
                member = await bot.get_chat_member(chat.id, user_id)

                # Agar foydalanuvchi obuna bo‘lmagan bo‘lsa
                if member.status in ("left", "kicked"):

                    # Kanal linki (username bo‘lsa to‘g‘ridan-to‘g‘ri, bo‘lmasa doimiy invite link)
                    if chat.username:
                        link = f"https://t.me/{chat.username}"
                    else:
                        # doimiy link olish
                        link = await bot.export_chat_invite_link(chat.id)

                    text = (
                        f"❌ Siz <a href=\"{link}\">{chat.title}</a> "
                        f"kanaliga obuna bo‘lishingiz kerak!"
                    )

                    # Xabar yuborish
                    if isinstance(obj, Message):  # obj ya'ni event(voqea) Message bo'lsa
                        await obj.answer(text, parse_mode="HTML")
                    else:  # event(voqea) CallbackQuery bo'lsa
                        await obj.message.answer(text, parse_mode="HTML")

                    return  # handler ishlamaydi

            except Exception as e:
                print(f"[SUBSCRIBE ERROR] {channel}: {e}")
                continue

        # Agar barcha kanallarga obuna bo‘lsa
        return await handler(event, data)
