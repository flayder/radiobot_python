import ffmpeg
import streamlink


def stream_YouTubeLive(tariff: int, music: dict, key: str):

    streams = streamlink.streams(music['audio'])
    if streams:
        if tariff != 1 and tariff != 0:
            stream = streams["worst"]

            if tariff == 2:
                process = ffmpeg.input('pipe:0').output(key, format='flv', vcodec='libx264',
                                                        acodec='aac', vf='scale=256:144').run_async(
                    pipe_stdin=True)
            elif tariff == 3:
                process = ffmpeg.input('pipe:0').output(key, format='flv', vcodec='libx264',
                                                        acodec='aac', vf='scale=640:360').run_async(
                    pipe_stdin=True)

            with stream.open() as fd:
                while True:
                    data = fd.read(1024)
                    if not data:
                        break
                    process.stdin.write(data)

            process.wait()




