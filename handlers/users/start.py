from aiogram import types
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart

from data.config import CHANNELS
from keyboards.inline import checkSubscribeInlineMarkup
from loader import dp, bot
from utils.misc.subscription import check


@dp.message(CommandStart())
async def bot_start(message: types.Message):
    '''
    Quyidagilar va o'rgatish uchun
    :param message:
    :return:
    '''
    text = f"Quyidagi kanallarga a'zo bo'ling:\n"
    fullSubs = True
    for channel in CHANNELS:
        chat = await bot.get_chat(channel)
        isSubs = await check(message.chat.id, channel)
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
        await message.answer(f"Salom, {message.from_user.full_name}!")
    else:
        await message.answer(f"Salom, {message.from_user.full_name}!" + f"\n{text}", reply_markup=await checkSubscribeInlineMarkup())