import pandas as pd
from aiogram import types
from aiogram.types import InputFile
from sqlalchemy.ext.asyncio import AsyncSession

from create_bot import bot
from db.models import Person, Chats


async def up3412(message: types.Message, session: AsyncSession):
    # Assuming Person and Chats are your SQLAlchemy models representing the database tables
    persons = await Person.get_all_users(session)
    chats = await Chats.get_all_chats(session)

    # Convert the list of Person objects to a list of dictionaries
    persons_data = [person.__dict__ for person in persons]

    # Convert the list of Chats objects to a list of dictionaries
    chats_data = [chat.__dict__ for chat in chats]

    # Create a DataFrame for persons and chats separately
    persons_df = pd.DataFrame(persons_data)
    chats_df = pd.DataFrame(chats_data)

    # Save both DataFrames to the same Excel file
    excel_filename = "output.xlsx"
    with pd.ExcelWriter(excel_filename, engine='xlsxwriter') as writer:
        persons_df.to_excel(writer, sheet_name='Persons', index=False)
        chats_df.to_excel(writer, sheet_name='Chats', index=False)

    excel_filename = "output.xlsx"

    await message.answer_document(document=InputFile(excel_filename))


async def add_money_user(message: types.Message, money: int, user_id: int, session: AsyncSession):

    person = await Person.obj(user_id, session)

    person.money = person.money + money

    await session.commit()

    await bot.send_message(454900446, f"✅ Баланс пользователя {person.username} пополнен на {money}$\nПополнял @{message.from_user.username}")
    await bot.send_message(1502101907, f"✅ Баланс пользователя {person.username} пополнен на {money}$\nПополнял @{message.from_user.username}")

    await message.answer("✅ Средства добавлены")


async def del_money_user(message: types.Message, money: int, user_id: int, session: AsyncSession):

    person = await Person.obj(user_id, session)

    person.money = person.money - money

    await session.commit()

    await message.answer("Средства сняты")




