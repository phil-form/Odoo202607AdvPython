import time
import threading

lock = threading.Lock()
counter = 0

def increment():
    global counter
    for _ in range(1_000_000):
        # Je verrouille la variable
        with lock:
            counter += 1
        time.sleep(0.01)

t = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t.start()
t2.start()

while True:
    # Je verrouille la variable
    with lock:
        print(counter)
    # Attention de ne verrouille que le stricte nécessaire
    # Car ici je verrouillerais la variable pendant 10 secondes or que j'ai juste besoin de la verrouille dans le print.
    time.sleep(10)
