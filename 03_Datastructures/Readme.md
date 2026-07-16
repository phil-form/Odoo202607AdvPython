from unittest import result

# Datastructures

## 0. Mesurer avant d'optimiser quoi que ce soit !

```python
import time

start = time.perf_counter()
function()
print(f"{time.perf_counter() - start:.3f}s")
```

```python
import cProfile

cProfile.run('function()')
```

### Complexité

| Complexité | n = 1000                 | n = 1 000 000 | Exemples                    | 
|-|--------------------------|---------------|-----------------------------|
| O(1) | Instantané | Instantané    | `dict[i]`, `deque.popleft()` |
| O(log n) | ~10 étapes | ~20 étapes    | `heappush` | 
| O(n)  | 1 000 | 1 000 000     | parcourt de liste, `max(list)` |
| O(n log n) | ~10 000 | ~20 000 000   | `sorted(list)` -> timsort | 
| O(n^2)    | 1 000 000 | 10^12 | double boucles, `pop(0)` dans une boucle |

## List :

| Opération                            | Coût        | Pourquoi                                                                               | 
|--------------------------------------|-------------|----------------------------------------------------------------------------------------|
| `l[i]`                               | O(1)        | Accès direct à l'espace mémoire                                                        | 
| `l[i] = x`                           | O(1)        | Accès direct à l'espace mémoire en écriture                                            | 
| `l.append(x)`                        | O(1) - O(n) | O(1) -> Suffisament de place réservée O(n) -> si besoin de recopier le tableau ailleur |
| `l.pop()` -> pop le dernière élément | O(1) | Rien à décaller/copier -> suppression du dernière élément |
| `l.pop(0)`, `l.insert(0, x)`          | O(n) | Ici on va devoir recopier tout les éléments du tableau à un nouvel espace mémorie |      
| `x in l` | O(n) | Parcourt la liste jusqu'à avoir trouvé l'élément voulu |
| `l.sort()` | O(n log n) | timsort |


**Cas classique de problème d'optimisation** -> J'utilise une liste comme file d'attente et je fais des pop(0) en boucle tant qu'il y a un élément dans la liste.
Dans ce cas là on est sur du O(n^2)

```text
|-----BASE ADDRESS-----|
| 1                    | <- l[0]
| 2                    |
| 3                    |
| 4                    |
| 5                    |
| 6                    |
|-----END  ADDRESS-----|
```
Copie 
```text
|-----BASE ADDRESS-----|
| 1                    | <- l[0]
| 2                    |
| 3                    |
| 4                    |
| 5                    |
| 6                    |
|-----END  ADDRESS-----|

Réserver une nouvelle address avec suffisament d'espace et copier le contenu à cette address.
|-----NEW BASE ADDRESS-----|
| 1                    | <- l[0]
| 2                    |
| 3                    |
| 4                    |
| 5                    |
| 6                    |
| 7                    |
|-----END  ADDRESS-----|
```

Fonctionnement réel : 
```text
|------BASE ADDRESS------|
| Address de l'élément 1 | -> pointe vers une address mémoire contenant l'élément 1.
| Address de l'élément 2 |
| Address de l'élément 3 |
| Address de l'élément 4 |
|------END  ADDRESS------|
```

Donc du coup peut importe la taille réel de l'élément 1 on a toujours 8bytes/éléments en mémoire (une address mémoire 64bits).

## collection.deque :

| Opération                                | Coût | Pourquoi                                                        | 
|------------------------------------------|------|-----------------------------------------------------------------|
| `l[i]`                                   | O(n) | Accès direct à l'espace mémoire Attenion qu'ici c'est O(n) en C | 
| `l[i] = x`                               | O(n) | Accès direct à l'espace mémoire en écriture Attenion qu'ici c'est O(n) en C                    | 
| `l.append(x)`                            | O(1) | Ajout à droite                                                  |
| `l.appendleft(x)`                        | O(1) | Ajout à gauche                                                  |
| `l.pop()` -> pop le dernière élément     | O(1) |                                                                 |
| `l.popleft()` -> pop le première élément | O(1) |                                                                 | 
| `x in l`                                 | O(n) | Parcourt la liste jusqu'à avoir trouvé l'élément voulu          |

**Liste chainée** 

```text
|---ADDRESS---|
| element 1   |
| ptr_next    | pointe vers Element 2 

|---ADDRESS---|
| element 2   |
| ptr_next    | 
```

Avantages :
- Pop and append au début et à la fin garanti en O(1)

Inconvénients :
- Lecture/assignation d'un élément n en directe plus long

À utiliser si vous avez fréquement des push ou pop front.

## Str 

Les `str` sont immuable : `s += "x"` ne modifie pas s mais recopie tout `s` à un nouvel espace mémoire.

```python
s = "Hello"

# O(n^2) !
for c in " world!": # O(n)
    s += c # O(n)

print(s)

s = "Hello"

# O(N)
s = ' '.join([s, "world !"])

# Dans ce cas ci au lieu d'avoir
# (copie de s + 1 élément -> ajout de l'élément) * n ou n est la taille des éléments à rajouter
# Avec le join on va avoir 2 boucles for d'affilé donc O(2N) au lieu de O(n^2) et donc O(N).
```

**String builder ou StringIO**

*O(N)*
```python
import io 

buffer = io.StringIO()

for part in parts:
    buffer.write(part)

result = buffer.getvalue()
```

## 4. Heapq : Priority Queue

```python
import heapq

tas = []
heapq.heappush(tas, 42) # O(log n)
heapq.heappush(tas, 17)

# Accèder au plus petit :
smallest = tas[0]

# Pop le plus petit
heapq.heappop(tas)

# Transformer une liste en heapq
heapq.heapify([1, 2, 3, 4, 5])
```

## 5. Dict, Set -> Algorithme avec hashage

| Opération                                | Coût | Pourquoi                                     | 
|------------------------------------------|------|----------------------------------------------|
| `l[i]`                                   | O(1) | Accès direct à l'espace mémoire              | 
| `l[i] = x`                               | O(1) | Accès direct à l'espace mémoire              |
| `x in l`                                 | O(1) | Va vérifier que l'élément à l'index x existe |

Pour les sets : 
- On les utilise beaucoup si on veut filtrer les données d'un tableau pour supprimer tous les doublons.

Dictionnaires : 
- Accès rapide par clé/valeur

```python
my_dict = {
    "a": 1,
    "b": 1,
    "c": 1,
    "d": 1,
}

person = {
    "firstname": "Jean-Paul",
    "lastname": "Shackleton",
    "age": 3
}
```

**Contraintes** : Les clés doivent être des éléments immuables pour le hashage -> donc pas de list,... 

Clé correctes : str, int, float

## 6. Récap :

| Besoin                                                                 | Structure                  |
|------------------------------------------------------------------------|----------------------------|
| accès par index et ajout à la fin uniquement                           | `list`                     |
| File FIFO, ajout/retrait fréquent aux extrémitées (fenêtre glissante). | `deque`                    |
| Les "k" derniers éléments | `deque(maxlen=k)`          |
| Test d'appartenance rapide, ou dédoublonnage | `set`                      |
| Association clé -> valeur | `dict`                     |
| Comptage d'élément | `collections.Counter`      |
| Recherche fréquente du min ou max | `heapq`                    |
| Construction incrémentale de chaines de caractères | `''.join` ou `io.StringIO` | 