import threading
import time


def worker(name: str, sleep_time: float, repeat: int):
    for i in range(repeat):
        print(f"Thread : {name} start & wait for {sleep_time}s")
        time.sleep(sleep_time)
        print(f"Thread : {name} ended")


threads = []
# Création du thread
threads.append(threading.Thread(target=worker, args=("worker 1", 2.0, 10)))
threads.append(threading.Thread(target=worker, args=("worker 2", 2.0, 10)))
threads.append(threading.Thread(target=worker, args=("worker 3", 2.0, 10)))
threads.append(threading.Thread(target=worker, args=("worker 4", 2.0, 10)))
threads.append(threading.Thread(target=worker, args=("worker 5", 2.0, 10)))

for t in threads:
    # Démarrage du thread
    t.start()

for i in range(10):
    print("From main thread")
    time.sleep(3.0)

for t in threads:
    # On attends que le thread ai fini.
    t.join()

print("End")