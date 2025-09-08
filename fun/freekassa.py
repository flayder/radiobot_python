import hashlib
import random

from aiogram import types

from create_bot import bot


def get_mb5(order_id: int, price: int, shop_id: int):
    secret_word = 'Q6hU0/{og?lSv=S'

    currency = 'USD'

    data_string = f'{shop_id}:{price}:{secret_word}:{currency}:{order_id}'
    signature = hashlib.md5(data_string.encode('utf-8')).hexdigest()

    return signature


async def get_freekassa_url(price: int, user_id: int):
    SHOP_ID = 44604

    old_price = price
    
    price += int(price * 0.025)

    order_id = random.randint(1, 99999999999)

    key = get_mb5(order_id, price, SHOP_ID)

    link = await bot.create_invoice_link(title="Пополнение баланса", description=f"Пополнение баланса на {old_price}$" ,payload=f"{user_id}|{old_price}", provider_token="", currency="XTR", prices=[
        types.LabeledPrice(
            f"Пополнение баланса на {old_price}$", int(price/0.02)
        )
    ])
    
    url = f'https://pay.fk.money/?m={SHOP_ID}&oa={price}&currency=USD&o={order_id}&s={key}&us_userId={user_id}'

    return url, link



