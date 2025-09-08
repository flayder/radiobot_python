import ffmpeg


def stream_myAudio(music: dict, key: str):
    try:
        ffmpeg.input(music["audio"], re="-re").output(key, vcodec="libx264", acodec="aac", format="flv").run(
            overwrite_output=True)
    except Exception as e:
        print(e)


