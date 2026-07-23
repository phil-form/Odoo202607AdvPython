```python
def fib(n: int) -> int:
    if n < 2:
        return n
    
    return fib(n - 1) + fib(n - 2)
```

```python
def fib(n: int) -> int:
    a, b = 0, 1
    
    for i in range(n):
        a, b = b, a + b
        
    return a
```

```python
fib_values = {}

def fib(n: int) -> int:
    if n in fib_values:
        return fib_values[n]
    
    if n < 2:
        return n
    
    fib_values[n] = fib(n - 1) + fib(n - 2)

    return fib_values[n]
```

Exemple de cache custom (utiliser le décorateur python -> codé en C)
```python
cache_values = {}

def cache(func):
    global cache_values
    def inner(n):
        if n in cache_values:
            return cache_values[n]
        
        cache_values[n] = func(n)
        return cache_values[n]
    return inner

# quand j'appelle fib ce qui est appellé avec le décorateur est :
# cache(fib) -> innner(n) -> fib(n)
@cache
def fib(n: int) -> int:
    if n in fib_values:
        return fib_values[n]
    
    if n < 2:
        return n
    
    return fib(n - 1) + fib(n - 2)
```

Le décorateur @cache
```python
from functools import cache

@cache
def fib(n: int) -> int:
    if n < 2:
        return n
    
    return fib(n - 1) + fib(n - 2)
```

Le décorateur @lru_cache
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def fib(n: int) -> int:
    if n < 2:
        return n
    
    return fib(n - 1) + fib(n - 2)
```

Donc avec @cache et @lru_cache :
* Je mets automatiquement en cache les valeurs sortie par ma fonction récurisve.
* Il faut impérativement que les paramètres soient hashable -> des hashtables sont utilisé derrière
* Attention que la récursion reste une récursion malgré le cache -> il y a toujours des appels récursif
Donc la profondeur bornée par RecursionError (~1000) sera appliqué.









