from create_bot import dp, bot

from aiogram.types import ContentTypes
from aiogram import types


from sqlalchemy.ext.asyncio import AsyncSession
from db.db import session_db
from db.models import Person


@session_db
async def balance_commit(user_id: int, price: int, session: AsyncSession):

    person = await Person.obj(user_id, session)
    chats = person.chats
    # if len(chats) >= 1:
    #     price = price*1.05
    # elif len(chats) >=10:
    #     price = price*1.1
    person.money = person.money + price
    user_name = person.username
    await session.commit()

    await bot.send_message(user_id, f"✅ Оплата прошла успешно, ваш баланс пополнен на {price}$")

    await bot.send_message(454900446, f"✅ Оплата прошла успешно, баланс пользователя {user_name} пополнен на {price}$")
    await bot.send_message(1502101907, f"✅ Оплата прошла успешно, баланс пользователя {user_name} пополнен на {price}$")

@dp.pre_checkout_query_handler(lambda query: True)
async def checkout(pre_checkout_query: types.PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)


@dp.message_handler(content_types=ContentTypes.SUCCESSFUL_PAYMENT)
async def got_payment(message: types.Message):
    payload = message.successful_payment.invoice_payload.split("|")
    await balance_commit(int(payload[0]), int(payload[1]))


