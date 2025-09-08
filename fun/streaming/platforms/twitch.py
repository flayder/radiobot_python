import ffmpeg
import streamlink


def stream_twitch(tariff: int, key: str, music: dict):
    print(music)
    streams = streamlink.streams('twitch.tv/' + music['audio'])
    if streams:

        if tariff == 1 or tariff == 0:
            stream = streams["audio_only"]
        elif tariff == 2:
            stream = streams["144p"]
        else:
            stream = streams["360p"]

        # Set up FFmpeg process to read from the stream and write to RTMP
        process = (
            ffmpeg.input('pipe:0').output(key, format='flv', vcodec='libx264',
                                          acodec='aac').run_async(
                pipe_stdin=True)
        )

        # Open the stream
        with stream.open() as fd:
            # Read the stream content and write to the FFmpeg process
            while True:
                data = fd.read(1024)
                if not data:
                    break
                process.stdin.write(data)

        # Wait for the FFmpeg process to complete
        process.wait()









