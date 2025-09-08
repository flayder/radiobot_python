from os import getenv
import logging
import asyncio
import requests

from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.ERROR)


def get_po_token():
    data = requests.get("http://localhost:5000/generate-po-token")
    return tuple(data.json().values())

PO_TOKEN = get_po_token()


TOKEN = '5116733867:AAGQH71SU0-2EznIpQVzTo_mX5wV4yBf0zI'
TOKENc = '5240863824:AAFv80NFB-6ab9aIImJ6bB0bLHxamov9aUM'


chats_for_sub = ['@RadiobroadcastON']
postgres = {
    "host": getenv("HOST"),
    "database": getenv("DB"),
    "user": getenv("LOGIN"),
    "password": getenv("PASSWORD")
}

price_tariff_0 = 0
price_tariff_1 = 5
price_tariff_2 = 15
price_tariff_3 = 25


resource_format_smile = {
    "radio": "🎶",
    "my_audio": "🎶",
    "youtube": "🎶🎦",
    "youtube_live": "🎦",
    "twitch": "🎶🎦",
    "iptv": "🎦",
    "other": "🎶"
}

tariff_limits = {
    0: 50,
    1: 200,
    2: 500,
    3: 1024
}

sponsored_musics = [
    {
        "id": "sponsor_1",
        "name": "💎 Радио Premium (Спонсор)",
        "audio": "https://listen2.rpfm.ru/premium128",
        "type": "radio",
        "description": "💎 Лучшая радио музыка для вас, и для ваших слушателей"
    }
]


resource_limit = 50


