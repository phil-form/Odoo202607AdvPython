from _testcapi import awaitTypefrom random import random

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

        # Traitementfrom threading import Thread


def square_sum(thread: int, result: list[int], start: int, stop: int) -> None:
    for i in range(start + thread, stop, len(result)):
        result[thread] += i ** 2
    return


def main():
    result = [0, 0, 0, 0]
    start = 1
    stop = 1_000_001
    pool = [Thread(target=square_sum, args=(i, result, start, stop)) for i in range(len(result))]

    for thread in pool:
        thread.start()

    for thread in pool:
        thread.join()

    print(result, sum(result))
    return


if __name__ == "__main__":
    main()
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


## 7) Asyncio

```python
import time
import asyncio


async def dire(msg, delay):
    # Quand on utilise asyncio !
    # ne pas utiliser sleep, request.get, calcul intensif,...
    # Avec asyncio.sleep -> je dis que cet élément de l'event loop va dormir pend n seconds
    # Avec time.sleep -> je vais endormir le thread (sur lequel mon event tourne) pendant n seconds.
    await asyncio.sleep(delay)
    print(msg)


async def main():
    # Séquentiel -> 3 seconds d'exec -> donc aucun avantage.
    await dire("Hello 1", 1)
    await dire("Hello 2", 1)
    await dire("Hello 3", 1)
    
    # Concurrentiel -> 1 seconds 
    await asyncio.gather(dire("Hello 1", 1), dire("Hello 2", 1), dire("Hello 3", 1))
    
def main_non_async():
    # Je ne peux pas utiliser await en dehors d'une fonction async.
    await dire("Hello 3", 1)
    
asyncio.run(main())
```

Asyncio est vraiment prévu pour gérer des I/O (d'où ayncIO). Pour tout ce qui est calcul intensif, il sera extrêment lent
Donc les cas typique d'utilisation sont : 
- requête en base de donnée
- requête vers un serveur API, ... 
- ouverture de fichier
- ...

En gros toutes les tâches non bloquante (attenition qu'un input() est une tâche bloquante)

Attention de bien appelé les fonctions asyncio pour les appels :
- asyncio.sleep
- aiohttp

Un des gros avantages ici c'est que comme tout tourne sur un seul thread, on supprime les risques sur l'écriture et donc
pas besoin de lock.

## 8) Tâches, gather, gestion erreurs

```python
import asyncio

async def heavy_workload():
    print("start heavy workload")
    await asyncio.sleep(10)
    print("end heavy workload")

async def light_workload():
    await asyncio.sleep(0.1)

async def main():
    # Démarre la tache en arrière plan
    tache = asyncio.create_task(heavy_workload())

    await light_workload()
    await light_workload()
    await light_workload()
    await light_workload()
    await light_workload()
    
    # J'attends le résultat.
    result = await tache

    # Je peux aussi utiliser gather pour lancer un ensemble de tâches 
    await asyncio.gather(light_workload(), light_workload(), light_workload())

    # En cas d'exception je peux dire de retourner les exceptions 
    results = await asyncio.gather(light_workload(), light_workload(), light_workload(), return_exceptions=True)

    # Return exception à False (defaut) -> la première exception est propagée immédiatement mais les autres tâches continuent.
    # Return exception à True -> va renvoyer les exceptions dans les résultats -> gestion par l'utilisateur.
```

### Task group (python > 3.11)

```python
import asyncio
import random

async def f1(n):
    if n % 2 == 0:
        raise ValueError
    await asyncio.sleep(n * 10)
    
    return n ** n

async def main():
    try:
        async with asyncio.TaskGroup() as tg:
            t1 = tg.create_task(f1(1))
            t2 = tg.create_task(f1(2))
    
        res1 = t1.result()
        res2 = t2.result()
    except* Exception as group:
        for e in group.exceptions:
            print(e.message)
```

Avantage -> si une tâche échoue, les autres sont annulées proprement et les exceptions sont remontées dans un ExceptionGroup
-> à attraper avec un except

```python
import asyncio

async def workload(name, time):
    print(f"Workload {name} -> wait for {time}s")
    await asyncio.sleep(time)
    return f"Workload {name} done"
    
async def main():
    coros = [
        workload("light", 0.9),
        workload("medium", 2),
        workload("heavy", 10),
    ]
    
    for fut in asyncio.as_completed(coros):
        print(await fut)

asyncio.run(main())
```

## 9) Asyncio avancé 

* timeout
* Annulation propre
* Semaphore
* asyncio.Queue
* Generateur asyncrone

### Timeout

```python
import asyncio
import random

async def slow_server():
    sleeptime = random.randint(5,10)
    await asyncio.sleep(sleeptime)
    return "Timeout a lot"
    
async def demo_timeout():
    try:
        async with asyncio.timeout(5):
            await slow_server()
    except TimeoutError:
        print(" Operation timed out after 5s")
        
async def demo_timeout2():
    retry = 0
    async def _request_fct():
        async with asyncio.timeout(5):
            await slow_server()
    
    while retry <= 3:
        try:
            await _request_fct()
        except TimeoutError as e:
            print(" Operation timed out after 5s")
            if retry > 2:
                raise e
            retry += 1
```

### Annulation

```python
import asyncio

async def worker():
    try:
        while True:
            print("Worker -> work")
            await asyncio.sleep(0.3)
    except asyncio.CancelledError as e:
        print("Worker cancelled !")
        raise e # Toujours re-lever la CancelledError
    finally:
        print("Cleanup")

async def demo_cancelling():
    task = asyncio.create_task(worker())
    await asyncio.sleep(2)
    task.cancel() # Injecte le cancel error

    try:
        await task
    except asyncio.CancelledError:
        print("Task cancelled")
```

### Semaphore

```python
import time
import random
import asyncio

en_cours = 0
sem = asyncio.Semaphore(3)

async def request(i: int):
    global en_cours
    async with sem:
        en_cours += 1
        print(f"Requests in progress {en_cours}")
        await asyncio.sleep(random.uniform(0.2, 2))
        en_cours -= 1

async def demo_semaphores():
    start = time.perf_counter()
    await asyncio.gather(*(request(i) for i in range(1, 10)))
    print(f"Jamais plus de 3 requêtes en même temps")
```

### asyncio.Event

```python
import asyncio

download_task_event = asyncio.Event()
process_task_event = asyncio.Event()
data = []

async def download_task():
    global data
    count = 0
    while True:
        # attendre qu'on nous donne la main
        await download_task_event.wait()
        # Bien clear pour unset -> si non il reste set et il se lancera toujours
        download_task_event.clear()
        print("Downloading running")
        await asyncio.sleep(2)
        data.append(f"data {count}")
        count += 1
        # prévenir l'autre task qu'elle peut prendre la main
        process_task_event.set()

async def process_task():
    while True:
        await process_task_event.wait()
        process_task_event.clear()
        current = data[-1]
        print(f"Processing running {current}")
        await asyncio.sleep(2)
        download_task_event.set()

async def main():
    download_task_event.set()
    await asyncio.gather(process_task(), download_task())

asyncio.run(main())
```

### Queue

```python
import random
import asyncio

file = asyncio.Queue(maxsize=3)

async def producer():
    for i in range(1, 7):
        await file.put(f"job-{i}")
        print(f"send {i}")
        await asyncio.sleep(0.1)


async def consumer(name):
    while True:
        job = await file.get()
        await asyncio.sleep(random.uniform(0.2, 0.4))
        print(f"Consumer {name} -> {job}")
        file.task_done()

async def main():
    workers = [asyncio.create_task(consumer(f"{i}")) for i in (1, 2)]
    await producer()
    await file.join() # Rejoindre une fois que tout est traité (plus rien dans file)
    for w in workers:
        w.cancel()
    await asyncio.gather(*workers, return_exceptions=True)
    print("All cancelled")

asyncio.run(main())
```

### Generator

*rappel*
```python
def generator():
    for i in range(1_000_000_000):
        yield i

def file_generator():
    with open("large_csv.csv", 'r') as f:
        for line in f.readline():
            yield line

for line in file_generator():
    print(line)
```

```python
import asyncio


async def generator(n):
    for i in range(n):
        await asyncio.sleep(0.5)
        yield n

async def main():
    async for n in generator(100):
        print(f"{n}")

asyncio.run(main())
```

## 10) Threading in async

```python
import asyncio
import time

# Fonction NON-async
def blocking_task(name, delay):
    time.sleep(delay)
    return name

async def main():
    results = await asyncio.gather(asyncio.to_thread(blocking_task, "name", 10))
    
asyncio.run(main())
```

## 11) Http en async avec httpx

*! À ne pas faire !*
```python
import requests

async def request_data():
    # Attention que requests.get n'est pas une fonction async !!!
    resp = requests.get("https://www.perdu.com")

    return resp
```

La bonne manière
```python
import asyncio
import httpx

async def request_data():
    async with httpx.AsyncClient() as client:
        resp = await client.get("https://www.perdu.com")
        
        print(f"Status : {resp.status_code}")
        
        return resp

asyncio.run(request_data())
```

*timeout A*
```python
import asyncio
import httpx

async def request_data():
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get("https://www.perdu.com", timeout=3)
            
            print(f"Status : {resp.status_code}")
            
            return resp
        except httpx.TimeoutException:
            print("API timeout")
            raise

asyncio.run(request_data())
```

*timeout B (global timeout)*
```python
import asyncio
import httpx

async def request_data():
    try:
        async with asyncio.timeout(3.0):
            async with httpx.AsyncClient() as client:
                    resp = await client.get("https://www.perdu.com")
                    resp = await client.get("https://www.perdu.com")
                    resp = await client.get("https://www.perdu.com")
                    resp = await client.get("https://www.perdu.com")
                    
                    print(f"Status : {resp.status_code}")
                    
                    return resp
    except httpx.TimeoutException:
        print("API timeout")
        raise

asyncio.run(request_data())
```

*Gestion des erreurs*

```python
import asyncio
import httpx

async def get_data(client: httpx.AsyncClient, url):
    response = await client.get(url)
    response.raise_for_status()
    return response.json()
    
async def main():
    urls = [
        "https://httpbin.org/status/200",
        "https://httpbin.org/status/404",
        "https://httpbin.org/status/500",
        "https://httpbin.org/status/200",
    ]

    async with httpx.AsyncClient() as client:
        tasks = [get_data(client, u) for u in urls]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        for index, res in enumerate(results):
            if isinstance(res, Exception):
                print(f"Error on url {index} : {res}")
            else:
                print(f"Success {index} : {res}")

asyncio.run(main())
```










