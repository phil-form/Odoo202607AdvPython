import threading
import time
import random

cond = threading.Condition()

on_bridge = {"north": 0, "south": 0 }
waiting = {"north": 0, "south": 0 }
MAX_CAP = 3

def other_side(side):
    return "south" if side == "north" else "north"

def enter(side):
    with (cond):
        waiting[side] += 1
        cond.notify_all()
        while (on_bridge[other_side(side)] > 0
            or on_bridge[side] >= MAX_CAP
            or (waiting[other_side(side)] > 0 and on_bridge[side] > 0)
        ):
            cond.wait()

        waiting[side] -= 1
        on_bridge[side] += 1

        assert on_bridge[other_side(side)] == 0, "Le pont est bloqué"
        assert on_bridge[side] + on_bridge[other_side(side)] <= MAX_CAP, "Au dessus max cap"

def exit(side):
    with cond:
        on_bridge[side] -= 1
        cond.notify_all()

def car(n, side):
    time.sleep(random.uniform(0, 10))
    print(f"Car {n:>2} ({side} waiting)")
    enter(side)
    time.sleep(random.uniform(1, 4))
    print(f"Car {n:>2} ({side} crossing)")
    exit(side)
    print(f"Car {n:>2} ({side} exited)")

threads = [threading.Thread(target=car, args=(n, random.choice(["north", "south"]))) for n in range(1, 21)]
for t in threads:
    t.start()

for t in threads:
    t.join()

assert on_bridge == {"north": 0, "south": 0 }, "Car sill on bridge"
print("Bridge empty")