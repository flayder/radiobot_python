from pytubefix import YouTube
import ffmpeg

from config import PO_TOKEN


def stream_YouTube(tariff: int, music: dict, key: str):
    if tariff == 0 or tariff == 1:

        try:
            yt = YouTube(music['audio'], use_po_token=True, po_token_verifier=lambda: PO_TOKEN)
            streams = yt.streams.filter(only_audio=True).order_by('abr').desc()

            audio_url = streams.first().url

            ffmpeg.input(audio_url, re='-re').output(key, acodec='aac', format='flv').run()
        except Exception as e:
            print(e)

    elif tariff == 2:

        try:
            yt = YouTube(music['audio'], use_po_token=True, po_token_verifier=lambda: PO_TOKEN)
            streams = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()

            video_url = streams.first().url

            ffmpeg.input(video_url, format='mp4', re='-re').output(key, format='flv', vcodec='libx264',
                                                                   acodec='aac',
                                                                   vf='scale=256:144').run()  # 360p
        except Exception as e:
            print(e)
            pass

    else:

        try:
            yt = YouTube(music['audio'], use_po_token=True, po_token_verifier=lambda: PO_TOKEN)
            streams = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()

            video_url = streams.first().url

            ffmpeg.input(video_url, format='mp4', re='-re').output(key, format='flv', vcodec='libx264',
                                                                   acodec='aac',
                                                                   vf='scale=640:360').run()
        except Exception as e:
            print(e)
            pass
