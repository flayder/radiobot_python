import time
from datetime import datetime
from multiprocessing import Process

from fun.streaming.controls.run import run
from fun.streaming.controls.utils import kill_process


def streaming_custom(key: str, tariff: int, musics: dict):

    pid = 0

    while True:
        now = datetime.now()
        current_hour = now.hour
        current_minutes = now.minute

        if musics[str(current_hour)]:

            try:
                kill_process(pid)
            except: pass

            proc = Process(target=run, args=(key, tariff, musics[str(current_hour)],))
            proc.start()
            pid = proc.pid

        sleep_time = (60 - current_minutes) * 60
        time.sleep(sleep_time)









