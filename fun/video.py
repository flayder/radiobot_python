import ffmpeg
from pytubefix import YouTube
from config import PO_TOKEN
# def authorize(link: str):
#     yt = YouTube(link,
#                  use_oauth=True,
#                  allow_oauth_cache=True)
#     streams = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()
#
#     video_url = streams.first().url
#     print("")


def streem_Youtube_link(link: str, stream_link: str):

    yt = YouTube(link, use_po_token=True, po_token_verifier=lambda: PO_TOKEN)
    streams = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()

    video_url = streams.first().url

    ffmpeg.input(video_url, format='mp4', re='-re').output(stream_link, format='flv', vcodec='libx264', acodec='aac', vf='scale=640:360').run()



async def get_video_title(url):
    yt = YouTube(url, use_po_token=True, po_token_verifier=lambda: PO_TOKEN)
    return yt.title
