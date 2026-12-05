from aiogram import types

from loader import bot


async def set_default_commands():
    commands = [
            types.BotCommand(command="start", description="Botni ishga tushurish"),
            types.BotCommand(command="help", description="Yordam"),
            types.BotCommand(command="new_post", description="Ishlash uchun e'lon"),
        ]
    await bot.set_my_commands(
        commands, types.BotCommandScopeDefault()
    )
