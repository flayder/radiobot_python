from create_bot import bot
import re
from sqlalchemy.ext.asyncio import AsyncSession
from db.models import Person
from buttons.keyboard import Keyboard
from buttons.inline import Inline


async def check_for_sub(chat, id):
    try:
        user_channel_status = await bot.get_chat_member(chat_id=chat, user_id=id)

        if user_channel_status.status != 'left':
            return True
        else:
            return False
        # user_channel_status = re.findall(r"\w*", str(user_channel_status))
        # try:
        #     if user_channel_status[70]=='left':
        #         return False
        # except:
        #     try:
        #         if user_channel_status[60] == 'left':
        #             return False
        #     except:
        #         pass
        #     pass
        # # print(user_channel_status)
        # # for i in range(len(user_channel_status)):
        # #     print(i, user_channel_status[i])
        # return True
    except:
        return False
    # try:
    #     if user_channel_status[70] != 'left':
    #         # Условие для "подписанных"
    #         return True
    #     else:
    #         return False
    #         # Условие для тех, кто не подписан
    # except:
    #     if user_channel_status[60] != 'left':
    #         # Условие для "подписанных"
    #         return True
    #     else:
    #         return False
    #         # Условие для тех, кто не подписан

'''
old
async def start_message(message, session: AsyncSession):
    try:
        print(message.from_user.id, message.chat.id)
        await Person.register(message.from_user.id, message.from_user.first_name, message.from_user.username, session)

        markup = Keyboard.start()

        await bot.send_message(message.from_user.id,f"""
Приветствую {message.from_user.first_name}\n\n🔓 Со мной тебе будут доступные такие функции:

- Трансляция собственного аудио файла отправленного мне
- Трансляция радио с сайта https://pcradio.ru/ с возможностью выбора радиостанции
- Трансляция аудио YouTube
- Трансляция видео YouTube
- Трансляция стрима с Twitch
-----------------------------------------------

Также у меня еще есть несколько возможностей:

- Создание плейлиста со временем воспроизведения
- Можно подключать несколько чатов одновременно
и много чего еще

😉 Погнали, будет интересно
    
            """, disable_web_page_preview=True, reply_markup=markup)
    except:
        pass


async def start_from_unsub(message, arr_of_chanals):
    try:
        await bot.send_message(message.from_user.id,f"""
            Приветствую {message.from_user.first_name}\n
            Чтобы мною пользоваться подпишись на {arr_of_chanals}
            """)
    except:
        pass
'''
async def start_message(message, session: AsyncSession):
    try:
        print(message.from_user.id, message.chat.id)
        await Person.register(message.from_user.id, message.from_user.first_name, message.from_user.username, session)

        markup = Keyboard.start()

        await bot.send_message(message.from_user.id,f"""
Приветствую {message.from_user.first_name}\n\n🔓 Со мной тебе будут доступные такие функции:

- Трансляция собственного аудио файла отправленного мне
- Трансляция радио с сайта https://pcradio.ru/ с возможностью выбора радиостанции
- Трансляция стрима с Twitch
-----------------------------------------------

Также у меня еще есть несколько возможностей:

- Создание плейлиста со временем воспроизведения
- Можно подключать несколько чатов одновременно
и много чего еще

😉 Погнали, будет интересно
    
            """, disable_web_page_preview=True, reply_markup=markup)
    except:
        pass


async def start_from_unsub(message, arr_of_chanals):
    try:
        await bot.send_message(message.from_user.id,f"""
            Приветствую {message.from_user.first_name}\n
            Чтобы мною пользоваться подпишись на {arr_of_chanals}
            """)
    except:
        pass
