import ffmpeg


def stream_iptv(music: dict, key: str):
    try:
        ffmpeg.input(music['audio'], re='-re').output(key, vcodec='libx264', acodec='aac', format='flv',
                                                      vf='scale=256:144').run()
    except Exception as e:
        print(e)







