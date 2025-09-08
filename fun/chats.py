from datetime import datetime

from aiogram import types
from aiogram.dispatcher import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession

from buttons.inline import Inline
from create_bot import bot
from db.models import Person, Chats
from config import chats_for_sub
from fun.checking_chat import is_retranslate_url_from_chat
from aiogram.utils import markdown


async def get_my_chats(message: types.Message, session: AsyncSession, edit=False):
    person = await Person.obj(message.chat.id, session)

    chats_admins = []

    for chat_id in person.chats_admins:
        chat = await Chats.obj(chat_id, session)
        chats_admins.append({'name': chat.name, 'chat_id': chat_id})

    markup = Inline.get_my_chats(person.chats, chats_admins)

    if not edit:
        await bot.send_message(message.chat.id, "Ваши чаты", reply_markup=markup)
    else:
        await bot.edit_message_text(chat_id=message.chat.id, message_id=message.message_id, text="Ваши чаты",
                                    reply_markup=markup)


async def chat_add(message: types.Message, state: FSMContext):
    await message.edit_text(text="Введите Название чата")
    await state.set_state("chat_name")


'''
old
tariffs = [
        """
✅ Музыка с телефона
✅ Радиостанции
✅ Аудио с YouTube
✅ Аудио с стрима Twitch
❌ Видео с YouTube
❌ Видео стрим с Twitch
📁 Лимит файлов: 50 Мб
        """,
        """
✅ Музыка с телефона
✅ Радиостанции
✅ Аудио с YouTube
✅ Аудио с стрима Twitch
❌ Видео с YouTube
❌ Видео стрим с Twitch
📁📁 Лимит файлов: 200 Мб
        """,

        """
✅ Музыка с телефона
✅ Радиостанции
✅ Аудио с YouTube
✅ Аудио с стрима Twitch
✅ Видео с YouTube
✅ Видео стрим с Twitch
📁📁📁 Лимит файлов: 500 Мб
        """,
        """
✅ Музыка с телефона
✅ Радиостанции
✅ Аудио с YouTube
✅ Аудио с стрима Twitch
✅ Видео с YouTube
✅ Видео стрим с Twitch
📁📁📁📁 Лимит файлов: 1 Гб
        """

    ]
'''

async def get_chat(message: types.Message, chat_id: int, state: FSMContext, session: AsyncSession):
    await state.finish()

    await state.update_data(chat_id=chat_id)
    
    remains_day, remains_hours, remains_minutes = await chat_get_time(chat_id, session=session)

    chat = await Chats.obj(chat_id, session)

    if message.chat.id != chat.person_id:
        if message.chat.id not in chat.chat_admins:
            return

    if chat.person_id == message.chat.id:
        i_type = 'owner'
        i_type_rus = 'Владельцем'
    else:
        i_type = 'admin'
        i_type_rus = 'Администратором'

    tariffs = [
        """
✅ Музыка с телефона
✅ Радиостанции
✅ Аудио с стрима Twitch
❌ Видео стрим с Twitch
📁 Лимит файлов: 50 Мб
        """,
        """
✅ Музыка с телефона
✅ Радиостанции
✅ Аудио с стрима Twitch
❌ Видео стрим с Twitch
📁📁 Лимит файлов: 200 Мб
        """,

        """
✅ Музыка с телефона
✅ Радиостанции
✅ Аудио с стрима Twitch
✅ Видео стрим с Twitch
📁📁📁 Лимит файлов: 500 Мб
        """,
        """
✅ Музыка с телефона
✅ Радиостанции
✅ Аудио с стрима Twitch
✅ Видео стрим с Twitch
📁📁📁📁 Лимит файлов: 1 Гб
        """

    ]

    text = f"""
{chat.name}

Тариф №{chat.tariff}
{tariffs[chat.tariff]}
Вы являетесь {i_type_rus} 
    """

    markup = Inline.get_chat(i_type, remains_day, remains_hours, remains_minutes)

    await message.edit_text(text=text, reply_markup=markup)


async def chat_get_time(chat_id: int, session: AsyncSession):
    chat = await Chats.obj(chat_id, session)

    time_now = datetime.now().strftime('%H:%M %d-%m-%Y')
    d1 = datetime.strptime(chat.time, '%H:%M %d-%m-%Y')
    d2 = datetime.strptime(time_now, '%H:%M %d-%m-%Y')
    sacristy = (d1 - d2)

    remains_day = sacristy.days
    remains_hours = int(sacristy.seconds / 3600)
    remains_minutes = int(((sacristy.seconds - remains_hours * 3600) / 60))

    if sacristy.total_seconds() < 0:
        remains_day = 0
        remains_hours = 0
        remains_minutes = 0

    return remains_day, remains_hours, remains_minutes


def get_date_over_sync(data: str):
    time_now = datetime.now().strftime('%H:%M %d-%m-%Y')
    d1 = datetime.strptime(data, '%H:%M %d-%m-%Y')
    d2 = datetime.strptime(time_now, '%H:%M %d-%m-%Y')
    sacristy = (d1 - d2)

    remains_day = sacristy.days
    remains_hours = int(sacristy.seconds / 3600)
    remains_minutes = int(((sacristy.seconds - remains_hours * 3600) / 60))

    if sacristy.total_seconds() < 0:
        remains_day = 0
        remains_hours = 0
        remains_minutes = 0

    return remains_day, remains_hours, remains_minutes





