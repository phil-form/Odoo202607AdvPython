import threading
import time
from datetime import datetime

def clock():
    while True:
        print(datetime.now().strftime('%H:%M:%S'))
        time.sleep(1)

t = threading.Thread(target=clock, daemon=True)
t.start()

time.sleep(1)
print("Done")