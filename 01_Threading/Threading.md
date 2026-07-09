# Threading/Async en Python

## 1) Concept de bases 

### Concurrence vs Parallelisme

* Concurrentielles : Plusieurs thread mais sur le même coeur CPU
* Parallèle : Plusieurs process qui tournent sur différent coeur CPU -> typiquement le parallèle on le retrouve sur les GPU

### Famille de tâches : 

| Type          | Example | Résultat | 
|---------------| --------| ---------|
| I/O Bound     | Ouverture d'un fichier, lecture d'entrée utilisateur. | Le CPU doit attendre que l'opération finisse |
| CPU/GPU-Bound | Caculs de nombre premier, Compression, traitement d'image, ... | le CPU lance les calculs et le process attends les résultats |

Dans ce genre de cas on va souvent utiliser le threading pour pouvoir continuer l'exécution du thread principal pendant des
opérations lourdes. Le but ici est que ces opérations soient non bloquante.

Taches I/O -> on va utiliser le `threading` ou `asyncio`

CPU/GPU-Bound -> Ici si les mêmes opérations doivent être effectuées sur tout un set de données on va privilégier le `multiprocessing`
(programmation parallèle)

### Le GIL (Global Interperter Lock) -> CPython

L'idée est que l'interpréteur ne tourne que sur un seul thread, et donc python ne donne pas accèss directement au parallèlisme.

## 2) Threading : Bases 

```python 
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
```

## 3) Race condition et locks(mutex/semaphores)

Le problème vient des opérations d'écriture en simultané avec d'autres opérations de lecture ou d'écriture.

| opérations        | résultat |
|-------------------|----------|
| lecture/lecture   | Aucun problème. | 
| lecture/écriture  | Ici il faut se rappeler que le thread de lecture peut ne pas avoir terminé au moment ou le thread d'écriture prend la main. Et donc la lecture peut être corrompue par l'écriture |
| écriture/écriture | Ici si je modifie une variables/un fichier en même le quel des thread a priorité ? On ne sais le savoir, et donc on peut se retrouver avec des états instable ou incorrecte de variables en mémoire |

### Résolution -> les locks

Les locks sont des mécanismes qui garantissent que la variable ne peut être lue ou écrite que par un seul thread à la fois.

```python
import time
import threading

lock = threading.Lock()
counter = 0


def increment():
    global counter
    for _ in range(1_000_000):
        # Je verrouille la variable
        # Avec le with, le lock est instantanément libéré après les opérations encapsulées dans le with.
        with lock:
            counter += 1


while True:
    # Je verrouille la variable
    with lock:
        print(counter)
    # Attention de ne verrouille que le stricte nécessaire
    # Car ici je verrouillerais la variable pendant 10 secondes or que j'ai juste besoin de la verrouille dans le print.
    time.sleep(10)
```
    
### Problème n1 Deadlock

```python
import time
import threading

lock = threading.Lock()
val = 0

def worker():
    while True:
        lock.acquire_lock()
        global val  
        if (val % 2  == 0):
            val += 1
            # Je continue, mais j'ai oublié de release le lock !
            # Le lock ne sera donc jamais release
            # Quand je vais tenter d'aquire le lock je vais être placer dans la liste d'attente
            # et le lock sera donc définitivement verrouiller car j'ai oublié de le déverrouiller sur un des 
            # Path.
            continue
        val += 2
        lock.release_lock()
```

Deux cas fréquents :
- Je verrouille une variable, mais j'oublie de la déverrouille dans un des path (multiple if imbriqué avec des return/continue/break) 

-> FAITES bien attention quand vous croiser ces mots clés en threading bien vérifier est-ce que quelque chose est lock, si oui 
est-ce qu'il a été unlock ?

- Utilisation de plusieurs locks à la fois, et j'oublie de déverrouiller le lock 2 et ne déverrouille que le premier.

-> Tendre, si possible, à ne pas utiliser simultanément plusieurs locks.   
-> Faites attiontions à bien déverrouillers tous les locks si il y en a plusieurs en cours d'utiliser,

- Utilisation de plusieurs locks, avoir un ordre différent d'aquire des locks dans les fonctions.
```python
import time
import threading

lock_val = threading.Lock()
lock_val2 = threading.Lock()
val = 0
val2 = 0

def thread1():
    with lock_val:
        print(" Thread 1 tien lock_val, tentative d'accès à lock_val2")
        time.sleep(0.2)
        
        if lock_val2.acquire(timeout=2):
            print("T1 a les deux locks")
            lock_val2.release()
        else:
            print("Lock val tenu par T1, lock_val2 tenu par T2")
            
def thread2():
    with lock_val2:
        print(" Thread 2 tien lock_val2, tentative d'accès à lock_val")
        time.sleep(0.2)
        
        if lock_val.acquire(timeout=2):
            print("T1 a les deux locks")
            lock_val.release()
        else:
            print("Lock val tenu par T1, lock_val2 tenu par T2")
```

Ici le lock_val  est récupérer par thread1, quand il sleep -> thread2 prend le relais lock lock_val2, et quand thread1
reprend la main, il attend le lock_val2 qui tenu par thread2 et thread2 attend le lock_val tenu par thread1 

-> solution pour éviter le problème toujours acquérir les locks dans le même ordre.


## 4) Communication inter thread

```python
import time
import threading
from queue import Queue

lock = threading.Lock()
tasks = Queue()

def producer():
    for i in range(20):
        tasks.put(i)

def consumer():
    while True:
        current = tasks.get()

        if current is None:
            break

        # Traitement
        print(current)
        tasks.task_done()

tasks.join()
```

* La queue `put()`/`get()` sont déjà protèger par un lock.
* Je peux utiliser `Queue(maxsize=N)` créer une borne max sur `put()`.
* `join()` va attendre que toutes les soient marquées comme `task_done()`.
* Si il n'y a plus de tasks dans la queue elle va renvoyer `None`.

## 5) ThreadPoolExecutor

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
from random import randint
import time

def download(url):
    print(f"Downloading {url}") 
    
    sleep_time = randint(10)
    time.sleep(sleep_time)
    print(f"Downloaded {url}")
    
urls = []
    
with ThreadPoolExecutor(max_workers=10) as pool:
    # Méthode 1 
    for result in pool.map(download, urls):
        print(result)
    
    # Méthode 2
    futures = {pool.submit(download, u): u for u in urls}
    for fut in as_completed(futures):
        url = futures[fut]
        
        try:
            print(url, " -> ", fut.result())
        except Exception as e:
            print(url, " -> ", e)
```

## 6) Le GIL et multiprocessing 

Dans le cadre de calcul intensif CPU (pas de sleep etc)

| Methode | Temps         |
|--------|---------------|
|Séquentiel | 4seconds      |
| 4 threads avec GILs | ~4s vu que GIL empêche le parallelisme | 
| 4 Processus `ProcessPoolExecutor` | 1s/coeur |

```python
from concurrent.futures import ProcessPoolExecutor

def calcul_lourd():
    # Calcul intensif CPU
    pass

data = []

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=4) as pool:
        resulsts = list(pool.map(calcul_lourd, data))
```

* Chaque processus a *sa propre mémoire* et son propre GIL 
* Les données sont sérializer (pickle) -> copie et certaines choses ne sont pas sérialisable (lambda, socket)
* !!! bien vérifier le point d'entrée comme étant le main (pour éviter de réexécuter le code)
* Pour Python 3.13+ -> il y a en mode expérimental le free-thread (sans GIL); maintenant la norme reste le threading avec GIL en production