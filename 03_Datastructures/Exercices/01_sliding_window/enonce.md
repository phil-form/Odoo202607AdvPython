## Énoncé : Le Maximum de la Fenêtre Glissante

### Contexte

Vous recevez un tableau d'entiers et une taille de fenêtre fixe $k$. Cette fenêtre se déplace de la gauche vers la droite, un élément à la fois. À chaque position de la fenêtre, vous ne pouvez "voir" que les $k$ nombres qui se trouvent à l'intérieur.

Le but est de trouver le **maximum** à chaque étape du déplacement de la fenêtre.

### Objectif

Écrire une fonction qui calcule et renvoie la liste de ces maximums successifs.

### Consignes de codage

Vous devez écrire une fonction `max_fenetre_glissante(nums, k)` en Python.

* **`nums`** : Une liste d'entiers (`list[int]`).
* **`k`** : Un entier représentant la taille de la fenêtre ($1 \le k \le \text{len}(nums)$).
* **Valeur de retour** : Une liste d'entiers contenant le maximum de chaque fenêtre.

> ⚠️ **Attention aux pièges d'implémentation :**
> * **Approche Naïve :** Extraire la sous-liste à chaque étape et faire un `max()` dessus aura une complexité de $O(n \times k)$. Sur de très grands tableaux, cela provoquera un dépassement de temps (Time Limit Exceeded).
> * **Optimisation avec `deque` :** Vous devez utiliser une **`deque`** (du module `collections`) pour maintenir uniquement les indices des éléments utiles de la fenêtre actuelle. L'astuce est de garder cette `deque` **strictement décroissante** en valeur (une file monotone) afin que le maximum soit toujours accessible instantanément à l'avant (index `0`) en $O(1)$.
> 
> 

---

### Exemples de comportement attendu

#### Exemple 1 : Cas classique

```python
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3

# Fenêtre 1 : [1, 3, -1]   -> Max : 3
# Fenêtre 2 : [3, -1, -3]  -> Max : 3
# Fenêtre 3 : [-1, -3, 5]  -> Max : 5
# Fenêtre 4 : [-3, 5, 3]   -> Max : 5
# Fenêtre 5 : [5, 3, 6]    -> Max : 6
# Fenêtre 6 : [3, 6, 7]    -> Max : 7

print(max_fenetre_glissante(nums, k))
# Sortie attendue : [3, 3, 5, 5, 6, 7]

```

---

### Prototype de la fonction

```python
from collections import deque

def max_fenetre_glissante(nums: list[int], k: int) -> list[int]:
    """
    Trouve le maximum dans chaque fenêtre glissante de taille k.
    
    :param nums: Liste d'entiers à analyser
    :param k: Taille de la fenêtre glissante
    :return: Liste des maximums successifs
    """
    # Votre code ici
    pass

```

### Tests

```shell
python -m pytest test_sliding_window.py -v
```

```python
import time

from sliding_window import max_fenetre_glissante


def test_1_fenetre_de_taille_1():
    """Le résultat est identique au tableau d'origine."""
    assert max_fenetre_glissante([1, 3, -1, 5], 1) == [1, 3, -1, 5]


def test_2_fenetre_egale_au_tableau():
    assert max_fenetre_glissante([1, 3, -1, 5], 4) == [5]


def test_3_tableau_croissant():
    assert max_fenetre_glissante([1, 2, 3, 4, 5], 3) == [3, 4, 5]


def test_4_tableau_decroissant():
    assert max_fenetre_glissante([5, 4, 3, 2, 1], 3) == [5, 4, 3]


def test_5_elements_identiques():
    assert max_fenetre_glissante([2, 2, 2, 2], 2) == [2, 2, 2]


def test_6_cas_classique_valeurs_negatives():
    assert max_fenetre_glissante([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]


def test_7_performance():
    grand_tableau = list(range(50_000))
    k = 10_000

    debut = time.perf_counter()
    resultat = max_fenetre_glissante(grand_tableau, k)
    duree = time.perf_counter() - debut

    assert len(resultat) == 40_001, "Taille du résultat incorrecte"
    assert resultat[0] == 9_999 and resultat[-1] == 49_999, "Valeurs incorrectes"
    assert duree < 1.0, f"Trop lent ({duree:.2f}s) : complexité probablement O(n*k)"

```