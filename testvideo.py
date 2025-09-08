from pytube import YouTube
link = "https://youtu.be/h6ThkTo8Aes?si=2UQc6xpje_ix-qgt"


yt = YouTube(link, allow_oauth_cache=True)
streams = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()

video_url = streams.first().url
print(streams)
print(video_url)

# yt = YouTube(link)
# streams = yt.streams.filter(only_audio=True).order_by('abr').desc()
#
# print(streams)

# from pytube import YouTube
# import os
#
# yt = YouTube(link)
# print(yt.title)
# stream = yt.streams.first().url
# print(stream)
# stream.download()
