import threading
import time
from datetime import datetime

n = 1_000_000
NB_THREADS = 4

results = [0 for i in range(NB_THREADS)]

def square_sum(idx, begining, end):
    total = 0
    for i in range(begining, end):
        total += i * i

    results[idx] = total

threads = []
size = n // NB_THREADS

for i in range(NB_THREADS):
    start = i * size + 1
    end = (i + 1) * size + 1
    thread = threading.Thread(target=square_sum, args=(i, start, end))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

total = sum(results)
expected = sum(i * i for i in range(1, n + 1))
print(f"Total : {total} | Expected : {expected}")