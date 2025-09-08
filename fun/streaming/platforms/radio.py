import ffmpeg
import logging
import time

logging.basicConfig(level=logging.DEBUG)

def stream_radio(music: dict, key: str):
    while True:
        try:
            logging.debug("Starting the stream with audio: %s and key: %s", music['audio'], key)
            process = (
                ffmpeg
                .input(music['audio'], re='-re')
                .output(key, vcodec='libx264', acodec='aac', format='flv')
                .run_async(pipe_stderr=True)
            )
            while True:
                output = process.stderr.readline()
                if output == b'' and process.poll() is not None:
                    break
                if output:
                    logging.debug(output.strip())
            logging.debug("Stream ended successfully.")
        except ffmpeg.Error as e:
            logging.error("Error during streaming: %s", e)
        except Exception as e:
            logging.error("Unexpected error: %s", e)
        finally:
            time.sleep(5)

if __name__ == "__main__":
    music = {'audio': '/path/to/your/audio/file.mp3'}
    key = 'rtmp://your.stream.url/live'
    stream_radio(music, key)



