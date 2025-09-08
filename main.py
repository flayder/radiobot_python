from aiogram.utils import executor
import logging
from create_bot import dp
from db.db import global_init
from db.models import Chats
from handlers.handlers import return_handlers
import handlers

async def init_bot(_):
    await global_init()
    return_handlers(dp)

    await Chats.update_subscribe_type()

    print("🔥🔥🔥 Bot Started 🔥🔥🔥")

if __name__ == '__main__':
    executor.start_polling(dp, on_startup=init_bot)

