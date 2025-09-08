from aiogram import types
from aiogram.dispatcher import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession

from db.db import session_db
from fun.admin import up3412, add_money_user, del_money_user
from fun.chats import get_my_chats
from fun.view import instruction, my_audio, my_profile, rassilka


@session_db
async def text_handler(message: types.Message, session: AsyncSession, state: FSMContext):
    print(message.chat.id==message.from_id)
    if message.text == "👥 Мои чаты":
        await get_my_chats(message, session)
    if message.text == "💼 Профиль":
        await my_profile(message, session)
    if message.text == "📀 Библиотека":
        await my_audio(message, session)
    if message.text == "📑 Информация":
        await instruction(message)
    if message.text == "m222":
        await rassilka(message, state)
    if message.text == 'up3412':
        await up3412(message, session)
    if 'add_money_' in message.text:
        text_split = message.text.replace('add_money_', '').split('_')
        await add_money_user(message, money=int(text_split[0]), user_id=int(text_split[1]), session=session)
    if 'del_money_' in message.text:
        text_split = message.text.replace('del_money_', '').split('_')
        await del_money_user(message, money=int(text_split[0]), user_id=int(text_split[1]), session=session)



