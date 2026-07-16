import time

def function():
    for i in range(4_000_000):
                pass

start = time.perf_counter()
function()

print(f"{time.perf_counter() - start:.3f}s")

import cProfile

cProfile.run('function()')