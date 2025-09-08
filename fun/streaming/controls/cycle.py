from fun.chats import get_date_over_sync
from fun.streaming.controls.run import start_music_cycle


def streaming_cycle(key: str, tariff: int, musics: list, date: str):

    """
    Бесконечное вещание
    """

    while True:
        d, h, m = get_date_over_sync(date)
        if d + h + m != 0:
            start_music_cycle(key, tariff, musics)
        else:
            return
