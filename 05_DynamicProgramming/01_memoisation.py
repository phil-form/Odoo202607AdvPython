from functools import lru_cache, cache
import time


appels_fib = 0

def fib(n: int) -> int:
    global appels_fib
    appels_fib += 1
    if n < 2:
        return n
    time.sleep(0.00001)
    return fib(n - 1) + fib(n - 2)

appels_fib_cache = 0

@cache
def fib_cache(n: int) -> int:
    global appels_fib_cache
    appels_fib_cache += 1
    if n < 2:
        return n

    time.sleep(0.00001)
    return fib_cache(n - 1) + fib_cache(n - 2)

start = time.perf_counter()
print(fib(30))
print(f"appels_fib: {appels_fib} | time: {time.perf_counter() - start:.3f}s")
start = time.perf_counter()
print(fib_cache(30))
print(f"appels_fib_cache: {appels_fib_cache} | time: {time.perf_counter() - start:.3f}s")

