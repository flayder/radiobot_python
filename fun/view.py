import os
import time
from datetime import datetime, timedelta
from multiprocessing import Process

import asyncio

import psutil
import streamlink

import ffmpeg
from aiogram import types
from aiogram.dispatcher import FSMContext
from pytubefix import YouTube
from sqlalchemy.ext.asyncio import AsyncSession

from buttons.inline import Inline
from buttons.keyboard import Keyboard
from config import price_tariff_0, price_tariff_1, price_tariff_2, price_tariff_3, sponsored_musics
from create_bot import bot
from db.db import session_db
from db.models import Person, Chats
from fun.chats import get_my_chats, get_chat, chat_get_time, get_date_over_sync
from fun.checking_files_size import checking_for_size_limit
from fun.streaming.controls.custom import streaming_custom
from fun.streaming.controls.cycle import streaming_cycle
from fun.streaming.controls.utils import kill_process, chat_off, streem_manager_timer
from fun.streaming.platforms import *


# price_tariff_1=1
# price_tariff_2=2

async def show_tariff(message: types.Message, session: AsyncSession, state: FSMContext, tariff: int = 1, err: str = '',
                      edit: bool = False):
    person = await Person.obj(message.chat.id, session)

    if person.free_change:
        return await commit_tariff(message, tariff, session=session, state=state)
    
    tariff_0 = f"""
    
🎵 Предложение БЕСПЛАТНОГО Тарифа: Музыкальный План 🎵

📁 Музыка с телефона лимит на загрузку файлов 50 мб
✅ Радиостанции
✅ Аудио с YouTube
✅ Аудио с стрима Twitch
❌ Видео с YouTube
❌ Видео стрим с Twitch

БЕСПЛАТНО

❗ Данный тариф предлагается 1 раз и только для первого канала

{err}
    """

    tariff_1 = f"""
    
🎵 Предложение Тарифа 1: Музыкальный План 🎵

📁📁 Музыка с телефона лимит на загрузку файлов 200 мб
✅ Радиостанции
✅ Аудио с YouTube
✅ Аудио с стрима Twitch
❌ Видео с YouTube
❌ Видео стрим с Twitch

💰 Цена за месяц: ${price_tariff_1}.

❗ После выбора у вас снимется указанная плата и вы получите пакет на 30 дней

{err}
    """

    tariff_2 = f"""
🎵 Предложение Тарифа 2: Музыкальный План 🎵

📁📁📁 Музыка с телефона лимит на загрузку файлов 500 Мб
✅ Радиостанции
✅ Аудио с YouTube
✅ Аудио со стрима Twitch
✅ Видео с YouTube 144p
✅ Видео стрим с Twitch 144p

💰 Цена за месяц: ${price_tariff_2}.

❗ После выбора у вас снимется указанная плата и вы получите пакет на 30 дней

{err}
    """

    tariff_3 = f"""
🎵 Предложение Тарифа 3: Музыкальный План 🎵

📁📁📁📁 Музыка с телефона лимит на загрузку файлов 1 Гб
✅ Радиостанции
✅ Аудио с YouTube
✅ Аудио со стрима Twitch
✅ Видео с YouTube 360p
✅ Видео стрим с Twitch 360p

💰 Цена за месяц: ${price_tariff_3}.

❗ После выбора у вас снимется указанная плата и вы получите пакет на 30 дней

{err}
        """

    def selected_tariff():
        if tariff == 0:
            return tariff_0
        elif tariff == 1:
            return tariff_1
        elif tariff == 2:
            return tariff_2
        else:
            return tariff_3

    def next_tariff():
        if tariff == 0:
            return 1
        elif tariff == 1:
            return 2
        elif tariff == 2:
            return 3
        else:
            return 0

    def prev_tariff():
        if tariff == 0:
            return 3
        if tariff == 1:
            return 0
        elif tariff == 2:
            return 1
        else:
            return 2

    # selected_tariff = tariff_1 if tariff == 1 else tariff_2

    # next_tariff = 2 if tariff == 1 else 1

    data = await state.get_data()
    if 'by' in data:
        chat_id = data['chat_id']
        back = f'chat__{chat_id}'
    else:
        back = 'menu'

    markup = Inline.show_tariff(next_tariff(), prev_tariff(), tariff, back=back)

    if not edit:
        await message.answer(text=selected_tariff(), reply_markup=markup)
    else:
        await message.edit_text(text=selected_tariff(), reply_markup=markup)


async def other(message: types.Message, state: FSMContext):
    await message.edit_text(
        text="Добавление 🎶 своего потока. \n"\
            "Добавляйте поочередно столько ссылок, сколько Вам нужно.\n"\
            "📥 Отправьте название и ссылку через пробел в одну строку\n"\
            "\n"\
            "Например:\n"\
            "`AirTime 128` `http://135.181.108.241:8000/airtime_128`",
        parse_mode='Markdown', 
        disable_web_page_preview=True,
        reply_markup=Inline.add_music(False))
    await state.set_state("other")
    
async def commit_tariff(message: types.Message, tariff: int, session: AsyncSession, state: FSMContext,
                        edit: bool = False):
    person = await Person.obj(message.chat.id, session)
    def current_price_tariff():
        if tariff == 0:
            return price_tariff_0
        if tariff == 1:
            return price_tariff_1
        elif tariff == 2:
            return price_tariff_2
        else:
            return price_tariff_3

    # current_price_tariff = price_tariff_1 if tariff == 1 else price_tariff_2

    if person.money < current_price_tariff() and person.free_change == 0:
        return await show_tariff(message, tariff=tariff,
                                 err='❌ Не достаточно средств для подключения этого тарифа, пополните баланс в профиле чтобы продолжить',
                                 edit=True, state=state, session=session)
    
    if person.free_change == 0 and tariff == 0:
        return await show_tariff(message, tariff=tariff,
                                 err='❌ БЕСПЛАТНЫЙ тариф даётся только 1 раз и только на первый канал',
                                 edit=True, state=state, session=session)

    days = person.free_change if person.free_change != 0 else 30

    if person.free_change != 0:
        person.free_change = 0
    else:
        person.money = person.money - current_price_tariff()

    data = await state.get_data()

    await session.commit()

    if 'by' not in data:
        key = data['key']
        name = data['name']
        await Chats.register(user_id=message.chat.id, tariff=tariff, key=key, name=name, days=days, price_month=current_price_tariff(),
                             session=session)
        await message.answer("✅ Чат успешно зарегистрирован")
    else:
        chat_id = data['chat_id']
        chat = await Chats.obj(chat_id, session)
        chat.tariff = tariff
        date = (datetime.today() + timedelta(days=days)).strftime('%H:%M %d-%m-%Y')
        chat.time = date
        await session.commit()
        await get_chat(message, chat_id, state, session)


async def menu(message: types.Message, edit=False):
    if edit:
        await message.delete()

    markup = Keyboard.start()

    await message.answer(text='Меню', reply_markup=markup)


async def instruction(message: types.Message):
    text = """
Радио бот даёт возможность транслировать радио и видео с сайта radio.ru, сервера YouTube, Twitch в вашем телеграм чате или канале где вы являетесь владельцем


Тестовый период 3 дня аудио трансляций доступен всем новым пользователям в один чат или канал телеграм.

По окончании тестового периода пользователь может пополнить баланс бота для продолжения трансляций:
1 чат или 1 канал телеграм на 30 дней в аудио режиме (трансляции только аудио) с источникам радио ,YouTube, Twitch или личные аудио - цена 10$ (эквивалент валюты оплаты , если валюта отличается от доллара)


1 чат/1 канал в телеграм напротяжении 30 дней с доступом видео трансляций с YouTube, Twitch+аудио трансляции радио или собственной музыки  = 50$
(эквивалент валюты оплаты, если валюта отличается от доллара)


Возврат средств после пополнения депозита в боте невозможно 

Любые компенсации, акции или бонусы будут зачислены на баланс пользователя бота для оплаты работы сервиса


Чат техподдержки:
https://t.me/Radio_ChanneI

Контакты владельца:
@Vladimir_Vladimi
gidvelikiy@gmail.com

Принимая соглашения, клиент подтверждает, что ознакомлен с инструкцией по работе бота и не имеет возражений

Инструкция:
https://telegra.ph/Radio-Bot-v-TG-01-06

Видео инструкция:
https://t.me/Radio_ChanneI/504
    """

    await message.answer(text, disable_web_page_preview=True)


async def my_audio(message: types.Message, session: AsyncSession, edit=False):
    person = await Person.obj(message.chat.id, session)

    markup = Inline.my_music(person.musics)

    if edit:
        await message.edit_text("Раздел, в котором вы можете просмотреть, добавить и удалить ресурсы.\n"\
        "🎶 - только аудио. \n"\
        "🎶🎦 - аудио + видео\n"\
        "🎦 - только видео\n"\
        "Ваши ресурсы:", reply_markup=markup)
    else:
        await message.answer("Раздел, в котором вы можете просмотреть, добавить и удалить ресурсы.\n"\
        "🎶 - только аудио. \n"\
        "🎶🎦 - аудио + видео\n"\
        "🎦 - только видео\n"\
        "Ваши ресурсы:", reply_markup=markup)


async def add_music(message: types.Message):
    markup = Inline.add_music()

    await message.edit_text(text="Выберите источник добавления ресурса. \n"\
        "🎶 - только аудио. \n"\
        "🎶🎦 - аудио + видео\n"\
        "🎦 - только видео\n", reply_markup=markup)


async def radio(message: types.Message, state: FSMContext):
    await message.edit_text(text="Добавление 🎶 Радио. \n"\
        "Добавляйте поочередно столько радио, сколько Вам нужно.\n"\
        "📥 Отправьте ссылку на радиостанцию с сайта pcradio.ru\n\n"\
        "Например: https://pcradio.ru/radio/aura-radio",
                                disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    await state.set_state("radio")


async def top_radio(message: types.Message, state: FSMContext):
    await message.edit_text(text="Добавление 🎶 Радио. \n" \
                                 "Добавляйте поочередно столько радио, сколько Вам нужно.\n" \
                                 "📥 Отправьте ссылку на радиостанцию с сайта top-radio.ru\n\n" \
                                 "Например: https://top-radio.ru/kiev/best-fm-ukraina",
                            disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    await state.set_state("top_radio")

async def youtube(message: types.Message, state: FSMContext):
    await message.edit_text(
        text="Добавление 🎦 YouTube. \n"\
            "Добавляйте поочередно столько видео на YouTube, сколько Вам нужно.\n"\
            "📥 Отправьте ссылку на видео на YouTube\n"\
            "\n"\
            "Ссылка может быть такой:\n"\
            "1. https://www.youtube.com/watch?v={sometext}\n"\
            "2. https://youtu.be/{sometext}",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    await state.set_state("youtube")


async def youtube_live(message: types.Message, state: FSMContext):
    await message.edit_text(
        text="Добавление 🎦 YouTube LIVE. \n"\
            "Добавляйте поочередно столько прямых эфиров, сколько Вам нужно.\n"\
            "📥 Отправьте ссылку на прямой эфир на YouTube\n"\
            "\n"\
            "Ссылка может быть такой:\n"\
            "1. https://www.youtube.com/watch{sometext}\n"\
            "2. https://www.youtube.com/live/{sometext}",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    await state.set_state("youtube_live")


async def twitch(message: types.Message, state: FSMContext):
    await message.edit_text(
        text="Добавление 🎦 Twitch.\n"\
            "Добавляйте поочередно столько ников, сколько Вам нужно.\n"\
            "📥 Отправьте ник пользователя на котором идет стрим Twitch\n"\
            "\n"\
            "Например: nix",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    await state.set_state("twitch")

async def my_music(message: types.Message, session: AsyncSession, state: FSMContext):
    person = await Person.obj(message.chat.id, session)
    musics = person.musics
    chats = person.chats
    if not (await checking_for_size_limit(musics,chats)):
        return await message.edit_text(text="❗️❗️❗️ Общий вес всех файлов превышает Лимиты \n"\
            "❗️❗️❗️ Чтобы добавить ресурс, необходимо удалить старый \n"\
            "❗️❗️❗️ Добавьте файл размером не более 20Мб ", 
                                       reply_markup=Inline.back_to_library())
    await message.edit_text(
        text="Добавление🎶 Моя музыка. \n"\
            "Добавляйте поочередно столько аудио-файлов, сколько Вам нужно.\n"\
            "📥 Отправьте нам аудио с устройства",
        disable_web_page_preview=True, reply_markup=Inline.add_music(False))
    await state.set_state("my_music")


async def iptv(message: types.Message, state: FSMContext):
    await message.edit_text(
        text="Добавление 🎦 IpTV. \n"\
            "Добавляйте поочередно столько ссылок, сколько Вам нужно.\n"\
            "📥 Отправьте название и ссылку через пробел в одну строку\n"\
            "\n"\
            "Например:\n"\
            "`Eurodance` `https://eurodance90.catcast.tv/content/36987/index.m3u8`",
        parse_mode='Markdown', 
        disable_web_page_preview=True,
        reply_markup=Inline.add_music(False))
    await state.set_state("iptv")


async def music_settings(message: types.Message, music_index: str, state: FSMContext):

    print(music_index)

    if 'sponsor' in music_index:
        markup = Inline.music_settings(sponsor=True)

        for sponsor_music in sponsored_musics:
            if sponsor_music['id'] == music_index:
                await message.edit_text(
                    text=sponsor_music["description"],
                    reply_markup=markup)
                break

    else:

        await state.update_data(music_index=int(music_index))

        markup = Inline.music_settings()

        await message.edit_text(
            text="\n\n❗ Внимание: при удалении убедитесь, что аудио не используется в вещании чатов, иначе после удаления вещание может приостановиться",
            reply_markup=markup)


async def delete_audio(message: types.Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()

    music_index = data['music_index']

    person = await Person.obj(message.chat.id, session)

    musicList = person.musics

    try:
        if musicList[music_index]['type'] == 'my_audio':
            os.remove(musicList[music_index]['audio'])
    except: pass

    del musicList[music_index]

    person.musics = None
    await session.commit()
    person.musics = musicList
    await session.commit()

    await session.commit()
    await state.finish()

    await my_audio(message, session, True)


async def chat_efir(message: types.Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_index = data['chat_id']

    chat = await Chats.obj(chat_index, session)
    regime = chat.type

    markup = Inline.chat_efir(chat_index, regime)

    try:
        await message.edit_text(text="Режимы", reply_markup=markup)
    except:
        pass


async def chat_regime_edit(message: types.Message, chat_regime: str, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_index = data['chat_id']

    chat = await Chats.obj(chat_index, session)
    chat.type = chat_regime

    await session.commit()

    await chat_efir(message, state, session)


async def chat_Settings_CYCLE(message: types.Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_index = data['chat_id']

    chat = await Chats.obj(chat_index, session)
    musics = chat.cycle

    markup = Inline.chat_Settings_CYCLE(musics)

    await message.edit_text(
        text="Бесконечный режим\n\nДобавляйте аудио которые будут бесконечно играть и повторяться в чате",
        reply_markup=markup)


async def chat_CYCLE_add(message: types.Message, session: AsyncSession):
    person = await Person.obj(message.chat.id, session)

    markup = Inline.chat_CYCLE_add(person.musics)

    await message.edit_text(text="Выберите аудио", reply_markup=markup)


async def chat_CYCLE_add_(message: types.Message, music_index: str, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_index = data['chat_id']

    chat = await Chats.obj(chat_index, session)
    person = await Person.obj(user_id=message.chat.id, session=session)

    musicList: list = chat.cycle

    if "sponsor" in music_index:
        for sponsor_music in sponsored_musics:
            if sponsor_music['id'] == music_index:
                musicList.append(sponsor_music)
    else:
        musicList.append(person.musics[int(music_index)])

    chat.cycle = None
    await session.commit()
    chat.cycle = musicList
    await session.commit()

    await chat_Settings_CYCLE(message, state, session)


async def chat_CYCLE_del_(message: types.Message, music_index: int, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_index = data['chat_id']

    chat = await Chats.obj(chat_index, session)

    musicList: list = chat.cycle
    del musicList[music_index]

    chat.cycle = None
    await session.commit()
    chat.cycle = musicList
    await session.commit()

    await chat_Settings_CYCLE(message, state, session)


async def chat_Settings_SET(message: types.Message):
    markup = Inline.chat_Settings_SET()

    await message.edit_text(text="Настраиваемый режим\n\nДобавляйте аудио которые будут играть в определенный час",
                            reply_markup=markup)


async def chat_Settings_SET_time(message: types.Message, time_index: int, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_index = data['chat_id']
    await state.update_data(time_index=time_index)

    chat = await Chats.obj(chat_index, session)
    musics: dict = chat.custom

    markup = Inline.chat_Settings_SET_time(musics[str(time_index)])

    await message.edit_text(text=f"Настраиваемый режим\n\nДобавляйте аудио которые будут играть в {time_index}:00",
                            reply_markup=markup)


async def chat_Settings_SET_add(message: types.Message, state: FSMContext, session: AsyncSession):
    person = await Person.obj(message.chat.id, session)

    data = await state.get_data()
    time_index = data['time_index']

    markup = Inline.chat_Settings_SET_add(person.musics, time_index)

    await message.edit_text(text="Выберите аудио", reply_markup=markup)


async def chat_Settings_SET_add_(message: types.Message, music_index: str, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_index = data['chat_id']
    time_index = data['time_index']

    chat = await Chats.obj(chat_index, session)
    person = await Person.obj(user_id=message.chat.id, session=session)

    musicDict: dict = chat.custom

    if "sponsor" in music_index:
        for sponsor_music in sponsored_musics:
            if sponsor_music['id'] == music_index:
                musicDict[str(time_index)].append(sponsor_music)
    else:
        musicDict[str(time_index)].append(person.musics[int(music_index)])

    chat.custom = None
    await session.commit()
    chat.custom = musicDict
    await session.commit()

    await chat_Settings_SET_time(message, int(time_index), state, session)


async def chat_Settings_SET_del_(message: types.Message, music_index: int, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_index = data['chat_id']
    time_index = data['time_index']

    chat = await Chats.obj(chat_index, session)

    musicDict: dict = chat.custom
    del musicDict[str(time_index)][music_index]

    chat.custom = None
    await session.commit()
    chat.custom = musicDict
    await session.commit()

    await chat_Settings_SET_time(message, int(time_index), state, session)


async def chat_admins(message: types.Message, state: FSMContext, session: AsyncSession, edit=True):
    data = await state.get_data()
    chat_id = data['chat_id']

    chat = await Chats.obj(chat_id, session)

    admins = []

    for admin in chat.chat_admins:
        person = await Person.obj(admin, session)
        admins.append({'name': person.name, 'id': admin})

    markup = Inline.chat_admins(admins, chat_id)

    if edit:
        await message.edit_text(text="Админы", reply_markup=markup)
    else:
        await message.answer(text="Админы", reply_markup=markup)


async def chat_admins_add(message: types.Message, state: FSMContext, session: AsyncSession):
    await message.edit_text(text="✏ Введите id пользователя\n\nР.S: Его можно получить в профиле")
    await state.set_state('chat_admin_add')


async def my_profile(message: types.Message, session: AsyncSession, edit=False):
    person = await Person.obj(message.chat.id, session)
    def current_price(chat):
        if chat.tariff==1:
            return price_tariff_1
        elif chat.tariff==2:
            return price_tariff_2
        else:
            return price_tariff_3
    all_price_chats = 0
    for chat in person.chats:
        all_price_chats += current_price(chat)

    text = f"""
📌 Ваш id: {message.chat.id}

💰 Баланс: ${person.money}.
📈 Расход: ${all_price_chats}/месяц
    """

    markup = Inline.my_profile()

    if edit:
        await message.edit_text(text, reply_markup=markup)
    else:
        await message.answer(text, reply_markup=markup)


async def add_balance_freekassa(message: types.Message, state: FSMContext):
    text = '''💰 Введите сумму в долларах, на которою хотите пополнить баланс
При оплате эта сумма будет конвертирована по курсу метода оплаты'''
            
    await message.edit_text(text)
    await state.set_state('add_balance_freekassa')


async def add_balance_freekassa_(message: types.Message, money: int):
    text = """
Перейдите на страницу оплаты

❗ При проблеме с оплатой напишите @Vladimir_Vladimi
    """

    url = 'https://www.google.com'

    markup = Inline.add_balance_freekassa_(url, money)

    await message.edit_text(text, reply_markup=markup)


async def chat_editTariff(message: types.Message, state: FSMContext, session: AsyncSession):
    await state.update_data(by=True)

    await show_tariff(message, session, state, tariff=1, edit=True)


async def rassilka(message: types.Message, state: FSMContext):
    await message.answer("Введите текст рассылки: ")
    await state.set_state('m222')


async def textFreeChannels(message: types.Message, state: FSMContext):
    await message.answer("Введите текст рассылки для бесплатных каналов: ")
    await state.set_state('mailFreeChannels')


async def textAllChannels(message: types.Message, state: FSMContext):
    await message.answer("Введите текст рассылки для всех каналов: ")
    await state.set_state('mailAllChannels')


async def m222_start(message: types.Message, state: FSMContext, session: AsyncSession):
    get_all_ids = await Person.get_all_user_ids(session)

    data = await state.get_data()
    text = data['m222']

    await message.edit_text('Идет рассылка ⏳')

    users = 0

    for user in get_all_ids:
        try:
            await bot.send_message(user, text)
            users += 1
        except:
            pass

    await message.edit_text(f'✅ Разослано {users} пользователям')


async def mailFreeChannels_start(message: types.Message, state: FSMContext, session: AsyncSession):
    get_all_chats = await Chats.get_all_chats(session)

    data = await state.get_data()
    text = data['mailFreeChannels']

    await message.edit_text('Идет рассылка в БЕСПЛАТНЫЕ каналы⏳')

    channels = 0

    for chat in get_all_chats:
        try:
            if chat.tariff == 0:
                await bot.send_message(chat.name, text)
                channels += 1
        except:
            pass

    await message.edit_text(f'✅ Разослано в {channels} БЕСПЛАТНЫХ каналов')


async def mailAllChannels_start(message: types.Message, state: FSMContext, session: AsyncSession):
    get_all_chats = await Chats.get_all_chats(session)

    data = await state.get_data()
    text = data['mailAllChannels']

    await message.edit_text('Идет рассылка во ВСЕ каналы⏳')

    channels = 0

    for chat in get_all_chats:
        try:
            await bot.send_message(chat.name, text)
            channels += 1
        except:
            pass

    await message.edit_text(f'✅ Разослано в {channels} каналов')


async def chat_status(message: types.Message, state: FSMContext, session: AsyncSession, err: str = ''):
    data = await state.get_data()

    chat = await Chats.obj(data['chat_id'], session)

    admin = True if chat.person_id == message.chat.id else False

    if not chat.on:
        text = "Не включен"
        text_button = "🔥 Запустить"
    else:
        text = "Работает"
        text_button = "🚫 Выключить"

    markup = Inline.chat_status(text_button, data['chat_id'], admin)

    try:
        await message.edit_text(text="Статус: " + text + "\n\n" + err, reply_markup=markup)
    except:
        pass


async def chat_delete(message: types.Message):
    markup = Inline.chat_delete()

    await message.edit_text(
        text='❗ Вы точно хотите удалить чат?\n\n❗ Нажимая удалить чат, вы удаляете чат, но при этом средства не возвращаются на баланс. Вы несёте ответственность за свои деньги, которые оплатили при добавлении чата',
        reply_markup=markup)


async def chat_delete_commit(message: types.Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_id = data['chat_id']

    chat = await Chats.obj(chat_id, session)
    try:
        kill_process(chat.pid)
    except:
        pass

    admins_chat = chat.chat_admins

    await Chats.delete_chat(chat_id, session)

    for user in admins_chat:
        try:
            admin = await Person.obj(user, session)

            musicList = admin.chats_admins

            musicList.remove(chat_id)

            admin.chats_admins = None
            await session.commit()
            admin.chats_admins = musicList
            await session.commit()

        except:
            pass

    await message.edit_text("✅ Чат удален")


async def chat_run(message: types.Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    chat_id = data['chat_id']

    chat = await Chats.obj(chat_id, session)

    # Если трансляцию включена, то выключаем, ибо пользователь нажал выключить
    if chat.on is True:
        await chat_off(chat_id)

    # Включаем, пользователь нажал включить
    else:

        key = chat.key
        tariff = chat.tariff

        d, h, m = await chat_get_time(chat_id, session)
        if d + h + m == 0:
            return await chat_status(message, state, session,
                                     err='❗ Время подписки вышло, продлите подписку для запуска трансляции')

        # Если выбран цикл
        if chat.type == "CYCLE":
            try:
                musics = chat.cycle
                date = chat.time
                process = Process(target=streaming_cycle, args=(key, tariff, musics, date,))
                process.start()
                chat.pid = process.pid
                asyncio.create_task(streem_manager_timer(chat.person_id, chat_id, date, process.pid))
                chat.on = True
                await session.commit()
            except Exception as e:
                await bot.send_message(1012882762, str(e))
        # Если выбран кастомный вариант
        else:
            musics = chat.custom
            date = chat.time
            process = Process(target=streaming_custom, args=(key, tariff, musics,))
            process.start()
            chat.pid = process.pid
            asyncio.create_task(streem_manager_timer(chat.person_id, chat_id, date, process.pid))
            chat.on = True
            await session.commit()

    await chat_status(message, state, session)



