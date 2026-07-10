import threading
import time

print_lock = threading.Lock()

def compte_a_rebours(name, n):
    for i in range(n):
        # S'assurer que le \n est imprimé sur la même ligne (un thread pourrait venir imprimer son début de ligne
        # entre l'impression et le print du "end"
        print_lock.acquire()
        print(f"{name} : {i}", end="\n")
        print_lock.release()
        time.sleep(0.5)

t1 = threading.Thread(target=compte_a_rebours, args=("Alice", 5))
t2 = threading.Thread(target=compte_a_rebours, args=("Bob", 3))
t3 = threading.Thread(target=compte_a_rebours, args=("Charlie", 7))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("Done")