from aiogram.enums import ChatMemberStatus

from loader import bot


async def check(userId, channelId: int|str):
    member = await bot.get_chat_member(channelId, userId)
    return member.status in (
        ChatMemberStatus.ADMINISTRATOR,
        ChatMemberStatus.MEMBER,
        ChatMemberStatus.CREATOR
    )