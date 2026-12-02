from aiogram import F
from aiogram.types import CallbackQuery

from data.config import CHANNELS
from keyboards.inline import checkSubscribeInlineMarkup
from loader import dp, bot
from utils.misc.subscription import check


@dp.callback_query(F.data == 'checkSubscribeInlineButton')
async def checkSubscribeHandler(query: CallbackQuery):
    await query.answer()
    text = f"Quyidagi kanallarga a'zo bo'ling:\n"
    fullSubs = True
    for channel in CHANNELS:
        chat = await bot.get_chat(channel)
        isSubs = await check(query.message.chat.id, channel)
        fullSubs *= isSubs
        if not isSubs:
            if chat.username:
                link = f"https://t.me/{chat.username}"
            else:
                # doimiy link olish
                link = await bot.export_chat_invite_link(chat.id)
            inviteLink = f"<a href=\"{link}\">{chat.title}</a>"
            text += f"{inviteLink}\n"
    if fullSubs:
        await query.message.answer(f"Salom, {query.message.from_user.full_name}!")
    else:
        await query.message.answer(f"Salom, {query.message.from_user.full_name}!" + f"\n{text}",
                             reply_markup=await checkSubscribeInlineMarkup())