from fun.streaming.platforms import *


def run(key: str, tariff: int, music: dict):
    """
    Транслирует список переданных аудио
    """

    if music['type'] == 'youtube_live':
        stream_YouTubeLive(tariff, music, key)

    elif music['type'] == 'youtube':
        stream_YouTube(tariff, music, key)

    elif music['type'] == 'my_audio':
        stream_myAudio(music, key)

    elif music['type'] == 'radio':
        stream_radio(music, key)

    elif music['type'] == 'twitch':
        stream_twitch(tariff, key, music, )

    elif music['type'] == 'iptv':
        stream_iptv(music, key)
        
    elif music['type'] == "other":
        stream_other(music, key)


def start_music_cycle(key: str, tariff: int, musics: list):
    for music in musics:
        run(key, tariff, music)
