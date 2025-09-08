import asyncio

import psutil
from sqlalchemy.ext.asyncio import AsyncSession

from create_bot import bot
from db.db import session_db
from db.models import Chats
from fun.chats import get_date_over_sync


async def streem_manager_timer(admin_id: int, chat_id: int, date: str, pid: int):

    """
    Функция, которая следит за работой цикличного вещания
    Если процесс сам за собой не уследит, то ета функция как запасной наблюдатель
    """

    # Счетчик, который проверяет каждых 5 минут нужен ли этот cycle_manager_timer
    # Если он обнаружит что потока за которым она следит нет, функция ликвидируется
    time_check = 0

    count_messages_times = 0

    while True:
        d, h, m = get_date_over_sync(date)
        # Если оставшийся дни, часы, и минуты вместе дают 0, значит время закончилось, останавливаем трансляцию
        if d + h + m == 0:
            # Удаляем процесс, он не оплачен

            await chat_off(chat_id)

            return
        elif time_check == 600:
            chat = await Chats.obj_no_session(chat_id)
            if chat.pid != pid:
                # Останавливаем ето функцию-счетчик, он уже не нужен
                return
            time_check = 0
        elif d == 0 and count_messages_times >= 7200:
            chat = await Chats.obj_no_session(chat_id)
            count_messages_times = 0
            await bot.send_message(admin_id, f"❗️ Истекает срок стриминга в вашем чате {chat.name}, не забудьте продлить стримминг оплатив удобный вам тариф на месяц")
        else:
            await asyncio.sleep(60)
            time_check += 60
            count_messages_times += 60











def kill_process(pid: int):

    """
    Убивает процесс, и все его дочерние процессы тоже
    """

    parent = psutil.Process(pid)
    children = parent.children(recursive=True)
    for process in children:
        process.terminate()
    parent.terminate()


@session_db
async def chat_off(chat_id: int, session: AsyncSession):
    chat = await Chats.obj(chat_id, session)

    try:
        kill_process(chat.pid)
    except Exception as e:
        print(e)
        pass
    chat.pid = 0
    chat.on = False
    await session.commit()















