import os
from db.models import Chats, Person
from config import tariff_limits, resource_limit


def file_size(file_path):
    return os.path.getsize(file_path)


def get_max_tariff(chats: list[Chats]):

    if len(chats) == 0:
        max_tariff = 0
    else:
        max_tariff = chats[0].tariff

    for chat in chats:
        if chat.tariff > max_tariff:
            max_tariff = chat.tariff
        print("chat.tariff: ", chat.tariff)

    return max_tariff


async def checking_for_size_limit(musics, chats):
    files_size = 0
    for music in musics:
        try:
            if music["type"] == "my_audio":
                file_path = music["audio"]
                files_size += file_size(file_path)
        except: pass

    person_max_size = tariff_limits[get_max_tariff(chats)] * 1024 * 1024
    if files_size < person_max_size:
        return True
    else:
        return False
