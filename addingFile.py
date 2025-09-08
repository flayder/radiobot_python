import asyncio
from datetime import datetime, timedelta

from sqlalchemy.ext.asyncio import AsyncSession

from db.db import session_db, global_init
from db.models import Person, Chats
from fun.chats import get_date_over_sync


@session_db
async def script(session: AsyncSession):
    persons = await Person.get_all_users(session)

    for person in persons:
        if person.free_change > 500:
            person.free_change = 10
        else:
            person.free_change = 0

    await session.commit()

    chats = await Chats.get_all_chats(session)

    for chat in chats:

        time_over = get_date_over_sync(chat.time)

        if time_over[0] > 100:
            date = (datetime.today() + timedelta(days=10)).strftime('%H:%M %d-%m-%Y')
            chat.time = date

    await session.commit()


async def main():
    await global_init()

    await script()


if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
