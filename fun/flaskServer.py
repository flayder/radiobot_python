import asyncio

from flask import Flask, request
from sqlalchemy.ext.asyncio import AsyncSession

from create_bot import bot
from db.db import global_init, session_db, create_session
from db.models import Person, Chats

app = Flask(__name__)

@app.route('/pays', methods=['GET'])
def payment_notification():
    if request.args:
        amount = request.args.get('AMOUNT')
        user_id = request.args.get('us_userId')

        # Здесь вы можете добавить логику для обработки успешной оплаты
        try:
            loop = asyncio.new_event_loop()
            loop.run_until_complete(balance_commit(int(user_id), int(amount)))
        except: pass


    return 'Нет данных в запросе'

async def balance_commit(user_id: int, price: int):
    await global_init()

    async with create_session() as session:
        person = await Person.obj(user_id, session)
        chats = await person.chats
        if len(chats) >= 1:
            price = price*1.05
        elif len(chats) >=10:
            price = price*1.1
        person.money = person.money + price
        user_name = person.username
        await session.commit()

    await bot.send_message(user_id, f"✅ Оплата проша успешно, ваш баланс пополнен на {price}$")

    await bot.send_message(454900446, f"✅ Оплата проша успешно, баланс пользователя {user_name} пополнен на {price}$")
    await bot.send_message(1502101907, f"✅ Оплата проша успешно, баланс пользователя {user_name} пополнен на {price}$")





if __name__ == '__main__':
    app.run(host="127.0.0.1", port=80)

