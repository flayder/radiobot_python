import json
import os
import re

import aiohttp
import requests
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.utils.exceptions import FileIsTooBig
from bs4 import BeautifulSoup
from pytubefix import YouTube
from pytube.innertube import _default_clients
from sqlalchemy.ext.asyncio import AsyncSession

from config import PO_TOKEN

from buttons.inline import Inline
from create_bot import bot
from db.db import session_db
from db.models import Chats, Person
from fun.chats import get_my_chats
from fun.freekassa import get_freekassa_url
from fun.video import get_video_title
from fun.view import show_tariff, my_audio, chat_admins, my_profile
import ssl

ssl._create_default_https_context = ssl._create_unverified_context
_default_clients[ "ANDROID"][ "context"]["client"]["clientVersion"] = "19.08.35"
_default_clients["IOS"]["context"]["client"]["clientVersion"] = "19.08.35"
_default_clients[ "ANDROID_EMBED"][ "context"][ "client"]["clientVersion"] = "19.08.35"
_default_clients[ "IOS_EMBED"][ "context"]["client"]["clientVersion"] = "19.08.35"
_default_clients["IOS_MUSIC"][ "context"]["client"]["clientVersion"] = "6.41"
_default_clients[ "ANDROID_MUSIC"] = _default_clients[ "ANDROID_CREATOR" ]

@session_db
async def chat_name_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    if message.content_type == 'text':

        text = message.text

        await state.update_data(name=text)

        await message.answer("""
    ✏ Введите URL сервера и ключ голосового чата в одну строку, например:

    ```rtmps://dc5-1.rtmp.t.me/s/1580707423:qkzMythrDMB6VHVRIpdMXQ```

    P.S Ключи можна получить только с компютерной версии Telegram

            """, parse_mode='Markdown')
        await state.set_state("chat_key")

    else:
        await state.finish()
        return await message.answer("❌ Вы ввели не валидное название чата")


@session_db
async def chat_key_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    await state.finish()

    text = ''.join(message.text.split())

    if "rtmp.t.me/s/" not in text:
        return await message.answer("🚫 Не правильный ключ",
                                    reply_markup=Inline.back_menu())

    split = text.split('/s/')

    if len(split[-1]) != 33:
        return await message.answer("🚫 Не правильный ключ",
                                    reply_markup=Inline.back_menu())

    is_register = await Chats.is_register(key=text, session=session)

    if is_register:
        await message.answer("❌ Чат уже зарегистрирован")
        return await get_my_chats(message, session)

    chat_key_id = split[-1].split(':')[0]

    is_check_reuse = await Chats.get_key_check_reuse(chat_key_id=chat_key_id, session=session)

    if is_check_reuse:
        await message.answer("❌ Чат уже зарегистрирован")
        return await get_my_chats(message, session)

    await state.update_data(name=data['name'])
    await state.update_data(key=text)

    await show_tariff(message, state=state, session=session)


@session_db
async def radio_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    # await state.finish()

    text = message.text.split()

    if "https://pcradio.ru/radio/" not in text[0]:
        return await message.answer("🚫 Не верная ссылка", reply_markup=Inline.add_music(False))

    name, audio = await find_url_radio(text[0])

    if not name and not audio:
        return await message.answer("🚫 Возникла ошибка с добавлением радиостанции", reply_markup=Inline.add_music(False))

    person = await Person.obj(user_id=message.chat.id, session=session)

    musicList = person.musics

    true_in_list = False
    for music in musicList:
        if name == music['name']:
            true_in_list = True

    if not true_in_list:
        musicList.append({"name": name, "audio": audio, 'type': 'radio'})

    person.musics = None
    await session.commit()
    person.musics = musicList
    await session.commit()

    await message.answer(f"✅ {name} успешно добавлена")

    await message.answer(
        text="📥 Отправьте ссылку на радиостанцию с сайта pcradio.ru\n\nНапример: https://pcradio.ru/radio/aura-radio",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    # await my_audio(message, session)


async def fetch_data(url):
    return requests.get(url).text
    # async with aiohttp.ClientSession() as session:
    #     async with session.get(url) as response:
    #         return await response.text()


async def find_url_radio(url: str):
    res = await fetch_data(url)
    print(res)
    soup = BeautifulSoup(res, "html.parser")

    name_tag = soup.find('h1', class_="station-title")

    name = name_tag.text.replace("\n", "").replace("  ", "")[:20]

    input_element = soup.find('input', class_='station_id')

    data_server_value = input_element.get('data-server')

    audio = data_server_value.replace('https://stream', 'https://stream02')

    return name, audio


@session_db
async def top_radio(message: types.Message, state: FSMContext, session: AsyncSession):
    text = message.text.split()

    if "https://top-radio.ru/" not in text[0]:
        return await message.answer("🚫 Не верная ссылка", reply_markup=Inline.add_music(False))

    name, audio = await get_radio_TopRadio(text[0])

    if not name and not audio:
        return await message.answer("🚫 Возникла ошибка с добавлением радиостанции", reply_markup=Inline.add_music(False))

    person = await Person.obj(user_id=message.chat.id, session=session)

    musicList = person.musics

    true_in_list = False
    for music in musicList:
        if name == music['name']:
            true_in_list = True

    if not true_in_list:
        musicList.append({"name": name, "audio": audio, 'type': 'radio'})

    person.musics = None
    await session.commit()
    person.musics = musicList
    await session.commit()

    await message.answer(f"✅ {name} успешно добавлена")

    await message.answer(
        text="📥 Отправьте ссылку на радиостанцию с сайта top-radio.ru\n\nНапример: https://top-radio.ru/web/mir",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))


async def get_radio_TopRadio(url: str):
    try:
        res = await fetch_data(url)

        soup = BeautifulSoup(res, "html.parser")

        h1 = soup.find('h1')

        name = h1.text.replace('\n', '').replace('     ', '')

        pattern = r'var STREAMS = \'(.+?)\''

        matches = re.search(pattern, res)

        res_text = matches.group(1)

        return name, json.loads(res_text)[0]['url'].replace(' ', '')
    except:
        return None, None


@session_db
async def youtube_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    # await state.finish()

    try:
        text = message.text.split()
    except:
        text = ['None']

    if "https://www.youtube.com/watch?v" not in text[0] and 'https://youtu.be/' not in text[
        0] and 'https://www.youtube.com/live/' not in text[0]:
        return await message.answer("🚫 Не верная ссылка", reply_markup=Inline.add_music(False))

    name = await get_video_title(text[0])

    try:
        yt = YouTube(text[0], use_po_token=True, po_token_verifier=lambda: PO_TOKEN)
        streams = yt.streams.filter(only_audio=True).order_by('abr').desc()
    except Exception as e:
        return await message.answer("🚫 Не получилось добавить видео, скорее всего на видео есть запрет ютуба",
                                    reply_markup=Inline.add_music(False))

    person = await Person.obj(user_id=message.chat.id, session=session)

    musicList = person.musics

    true_in_list = False
    for music in musicList:
        if name == music['name']:
            true_in_list = True

    if not true_in_list:
        m_type = await state.get_state()
        musicList.append({"name": name, "audio": text[0], 'type': m_type})

    person.musics = None
    await session.commit()
    person.musics = musicList
    await session.commit()

    await message.answer(f"✅ {name} успешно добавлена")
    if await state.get_state() == "youtube":
        yt_url = " https://www.youtube.com/watch?v=W8mZBrauvSo"
    else:
        yt_url = "https://www.youtube.com/watch?v=21X5lGlDOfg"
    await message.answer(
        text=f"📥 Отправьте ссылку на YouTube ролик\n\nНапример:{yt_url}",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    # await my_audio(message, session)


@session_db
async def iptv_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    data_format = False
    try:
        text = message.text.split(" ")
        if len(text) == 2 and len(text[1]) > 1 and len(text[0]) > 0:
            name = text[0]
            audio = text[1]
        elif len(text) != 2 or len(text[1]) > 1 or len(text[0]) > 0:
            return await message.answer(
                "🚫 Не верная ссылка\n\n" \
                "📥 Отправьте название и ссылку через пробел в одну строку\n" \
                "\n" \
                "Например:\n" \
                "`Eurodance` `https://eurodance90.catcast.tv/content/36987/index.m3u8`",
                parse_mode='Markdown',
                reply_markup=Inline.add_music(False))
    except Exception as er:
        print(er)

    person = await Person.obj(user_id=message.chat.id, session=session)
    musicList = person.musics
    true_in_list = False
    for music in musicList:
        if name == music['name']:
            true_in_list = True
    if not true_in_list:
        m_type = await state.get_state()
        musicList.append({"name": name, "audio": audio, 'type': m_type})

    person.musics = None
    await session.commit()
    person.musics = musicList
    await session.commit()

    await message.answer(f"✅ {name} успешно добавлена")
    await message.answer(
        text="📥 Отправьте название и ссылку через пробел в одну строку\n" \
             "\n" \
             "Например:\n" \
             "`Eurodance` `https://eurodance90.catcast.tv/content/36987/index.m3u8`",
        parse_mode='Markdown',
        disable_web_page_preview=True,
        reply_markup=Inline.add_music(False))
    
@session_db
async def other_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    data_format = False
    try:
        text = message.text.split(" ")
        if len(text) == 2 and len(text[1]) > 1 and len(text[0]) > 0:
            name = text[0]
            audio = text[1]
        elif len(text) != 2 or len(text[1]) > 1 or len(text[0]) > 0:
            return await message.answer(
                "🚫 Не верная ссылка\n\n" \
                "📥 Отправьте название и ссылку через пробел в одну строку\n" \
                "\n" \
                "Например:\n" \
                "`AirTime_128` `http://135.181.108.241:8000/airtime_128`",
                parse_mode='Markdown',
                reply_markup=Inline.add_music(False))
    except Exception as er:
        print(er)

    person = await Person.obj(user_id=message.chat.id, session=session)
    musicList = person.musics
    true_in_list = False
    for music in musicList:
        if name == music['name']:
            true_in_list = True
    if not true_in_list:
        m_type = await state.get_state()
        musicList.append({"name": name, "audio": audio, 'type': m_type})

    person.musics = None
    await session.commit()
    person.musics = musicList
    await session.commit()

    await message.answer(f"✅ {name} успешно добавлена")
    await message.answer(
        text="📥 Отправьте название и ссылку через пробел в одну строку\n" \
             "\n" \
             "Например:\n" \
             "`AirTime_128` `http://135.181.108.241:8000/airtime_128`",
        parse_mode='Markdown',
        disable_web_page_preview=True,
        reply_markup=Inline.add_music(False))


@session_db
async def twitch_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    # await state.finish()

    text = message.text.split()

    person = await Person.obj(user_id=message.chat.id, session=session)

    musicList = person.musics

    twitch_name = f"Twitch: {text[0]}"

    true_in_list = False
    for music in musicList:
        if text == music['name']:
            true_in_list = True

    if not true_in_list:
        musicList.append({"name": twitch_name, "audio": text[0], 'type': 'twitch'})

    person.musics = None
    await session.commit()
    person.musics = musicList
    await session.commit()

    await message.answer(f"✅ {twitch_name} успешно добавлена")
    await message.answer(
        text="📥 Отправьте ник пользователя на котором идет стрим Twitch\n\nНапример: nix",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    # await my_audio(message, session)


@session_db
async def my_music_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    # await state.finish()

    if message.content_type != 'audio':
        return await message.answer('❌ Не соответствующий формат аудио', reply_markup=Inline.add_music(False))

    name = message.audio.title if message.audio.title is not None else message.audio.file_name.split('.')[0]
    file_id = message.audio.file_id

    person = await Person.obj(user_id=message.chat.id, session=session)

    musicList = person.musics

    try:
        file_path = f"audio/{name}.mp3"
        try:
            file = await bot.get_file(file_id)
        except FileIsTooBig:
            return await message.answer('❗️❗️❗️ Файл недопустимо много весит \n' \
                                        '❗️❗️❗️ Добавьте файл размером не более 20Мб ',
                                        reply_markup=Inline.back_to_library())
        if file.file_size > 1024 * 1024 * 20:
            return await message.answer('❗️❗️❗️ Файл недопустимо много весит \n' \
                                        '❗️❗️❗️ Добавьте файл размером не более 20Мб ',
                                        reply_markup=Inline.back_to_library())
        await file.download(file_path)

        true_in_list = False
        for music in musicList:
            if name == music['name']:
                true_in_list = True

        if not true_in_list:
            musicList.append({"name": name, "audio": file_path, 'type': 'my_audio'})

    except Exception:
        await message.answer('❌ Ошибка', reply_markup=Inline.add_music(False))

    person.musics = None
    await session.commit()
    person.musics = musicList
    await session.commit()

    await message.answer(f"✅ {name} успешно добавлена")
    await message.answer(
        text="📥 Отправьте нам аудио с устройства",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    # await my_audio(message, session)


@session_db
async def chat_admin_add_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_id = data['chat_id']

    await state.finish()

    await state.update_data(chat_id=chat_id)

    text = message.text

    try:
        int(text)
    except:
        await message.answer('❌ Id пользователя нужно вводить числом')
        await chat_admins(message, state, session, False)
        return

    person = await Person.is_register(int(text), session)

    if not person:
        await message.answer('❌ Пользователь с таким id не зарегистрирован в боте')
        await chat_admins(message, state, session, False)
        return

    person = await Person.obj(int(text), session)

    if person.user_id == message.chat.id:
        await message.answer('❌ Вы не можете добавить самих себя')
        await chat_admins(message, state, session, False)
        return

    musicList = person.chats_admins

    musicList.append(chat_id)

    person.chats_admins = None
    await session.commit()
    person.chats_admins = musicList
    await session.commit()

    chat = await Chats.obj(chat_id, session)

    musicList2 = chat.chat_admins

    musicList2.append(int(text))

    chat.chat_admins = None
    await session.commit()
    chat.chat_admins = musicList2
    await session.commit()

    await message.answer('✅ Админ добавлен')
    await chat_admins(message, state, session, False)


async def chat_admin_del(message: types.Message, user_id: int, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_id = data['chat_id']

    person = await Person.obj(user_id, session)

    if person.user_id == message.chat.id:
        await message.answer('❌ Вы не можете добавить самих себя')
        await chat_admins(message, state, session, False)
        return

    musicList = person.chats_admins

    musicList.remove(chat_id)

    person.chats_admins = None
    await session.commit()
    person.chats_admins = musicList
    await session.commit()

    chat = await Chats.obj(chat_id, session)

    musicList2 = chat.chat_admins

    musicList2.remove(user_id)

    chat.chat_admins = None
    await session.commit()
    chat.chat_admins = musicList2
    await session.commit()

    await chat_admins(message, state, session)


async def m222_commit(message: types.Message, state: FSMContext):
    await state.finish()

    text = message.text

    await state.update_data(m222=text)

    markup = Inline.m222()

    await message.answer('Подтвердить рассылку', reply_markup=markup)


async def mailFreeChannels(message: types.Message, state: FSMContext):
    await state.finish()

    text = message.text

    await state.update_data(mailFreeChannels=text)

    markup = Inline.mailFreeChannels()

    await message.answer('Подтвердить рассылку в БЕСПЛАТНЫЕ каналы', reply_markup=markup)

async def find_url_radio(url: str):
    res = await fetch_data(url)
    soup = BeautifulSoup(res, "html.parser")
    
    print(res)

    name_tag = soup.find('div', class_="station-title")
    print(name_tag)

    if name_tag is None:
        print("Error: 'station-title' not found")
        return None, None

    name = name_tag.text.replace("\n", "").replace("  ", "")[:20]

    input_element = soup.find('input', class_='station_id')

    if input_element is None:
        print("Error: 'station_id' input not found")
        return None, None

    data_server_value = input_element.get('data-server')
    audio = data_server_value.replace('https://stream', 'https://stream02')

    return name, audio


async def mailAllChannels(message: types.Message, state: FSMContext):
    await state.finish()

    text = message.text

    await state.update_data(mailAllChannels=text)

    markup = Inline.mailAllChannels()

    await message.answer('Подтвердить рассылку во ВСЕ каналы', reply_markup=markup)


@session_db
async def add_balance_freekassa_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    await state.finish()

    try:
        price = int(message.text)
    except:
        await message.answer("🚫 Сумму нужно вводить числом")
        return my_profile(message, session, True)

    free_url, stars_url = await get_freekassa_url(price, message.chat.id)
    
    

    markup = Inline.add_balance_freekassa_commit(free_url, stars=stars_url)

    await message.answer("🔰 Перейдите для оплаты", reply_markup=markup)






