## Énoncé : Optimisation du Planning de Livraison (Livreur d'Élite)

### Contexte

Tu incarnes un livreur indépendant à vélo. Plusieurs clients te proposent des courses pour la journée. Chaque course possède une **valeur** (ton pourboire), mais aussi une **deadline** (l'heure maximale, en minutes, à laquelle la course doit être terminée sous peine d'annulation).

Toutes les courses prennent exactement **1 minute** à être effectuées, et la journée commence à la minute $0$. Tu ne peux faire qu'une seule course à la fois.

### Objectif

L'objectif est de choisir et de planifier les courses de manière à **maximiser ton gain total**, tout en respectant strictement les deadlines de chaque course choisie.

### Consignes de codage

Tu dois écrire une fonction `max_gain_livraisons(courses)` en Python.

* **`courses`** : Une liste de dictionnaires. Chaque dictionnaire représente une course : `{"id": str, "deadline": int, "valeur": int}`.
* **Valeur de retour** : Un **entier** représentant le gain maximal cumulé.

> 💡 **Le piège et l'astuce algorithmique (Pourquoi utiliser `heapq` ?) :**
> Si tu tries simplement les courses par valeur ou par deadline, tu vas te faire piéger.
> La stratégie gagnante :
> 1. Trie d'abord toutes tes courses par **deadline croissante**.
> 2. Crée un tas (`heapq`) pour stocker les **valeurs** des courses que tu acceptes provisoirement.
> 3. Parcours les courses triées. Pour chaque course, ajoute sa valeur dans ton tas.
> 4. Si le nombre de courses dans ton tas dépasse la deadline de la course actuelle (c'est-à-dire que tu n'as plus assez de temps physique pour tout livrer), **éjecte immédiatement la course la moins rentable de ton tas** (le minimum, accessible en $O(1)$ grâce au tas).
> 
> 

---

### Exemple de comportement attendu

```python
courses = [
    {"id": "A", "deadline": 1, "valeur": 40},
    {"id": "B", "deadline": 1, "valeur": 10},
    {"id": "C", "deadline": 2, "valeur": 50},
    {"id": "D", "deadline": 2, "valeur": 60}
]

# À la minute 1, les courses A et B expirent. On ne peut en faire qu'une. On choisit A (40).
# À la minute 2, les courses C et D expirent. On peut faire l'une d'elles à la minute 1 (à la place de A) et l'autre à la minute 2.
# Le choix optimal est de faire A à la minute 1 (40) ou C, et D à la minute 2 (60).
# Attends... Si on fait C (50) à la minute 1 et D (60) à la minute 2, on gagne 110 ! C'est mieux que d'avoir pris A.

print(max_gain_livraisons(courses)) 
# Sortie attendue : 110

```

---

### Prototype de la fonction

```python
import heapq

def max_gain_livraisons(courses: list[dict]) -> int:
    """
    Calcule le gain maximum possible en choisissant les courses de manière optimale.
    
    :param courses: Liste de dictionnaires, ex: [{"id": "A", "deadline": 2, "valeur": 50}]
    :return: Gain total maximal (int)
    """
    # À toi de jouer
    pass

```

---

### Suite de Tests

```shell
python -m pytest test_delivery_planning.py -v
```

```python
import random
import time

from delivery_planning import max_gain_livraisons


def test_1_aucune_course():
    assert max_gain_livraisons([]) == 0, "Sans course, le gain est de 0"


def test_2_deadlines_identiques_arbitrage():
    courses = [
        {"id": "A", "deadline": 1, "valeur": 20},
        {"id": "B", "deadline": 1, "valeur": 100},
        {"id": "C", "deadline": 1, "valeur": 50},
    ]
    assert max_gain_livraisons(courses) == 100, "On doit prendre seulement la plus rentable"


def test_3_changement_d_avis():
    courses = [
        {"id": "A", "deadline": 1, "valeur": 40},
        {"id": "B", "deadline": 1, "valeur": 10},
        {"id": "C", "deadline": 2, "valeur": 50},
        {"id": "D", "deadline": 2, "valeur": 60},
    ]
    assert max_gain_livraisons(courses) == 110, "L'optimum est 110 (50 + 60)"


def test_4_melange_deadlines_et_valeurs():
    courses = [
        {"id": "A", "deadline": 2, "valeur": 10},
        {"id": "B", "deadline": 2, "valeur": 15},
        {"id": "C", "deadline": 1, "valeur": 100},
        {"id": "D", "deadline": 3, "valeur": 5},
    ]
    assert max_gain_livraisons(courses) == 120, "L'optimum est 120 (100 + 15 + 5)"


def test_5_performance_ejections_massives():
    random.seed(42)
    courses = [
        {
            "id": f"C_{i}",
            "deadline": random.randint(1, 500),
            "valeur": random.randint(10, 1000),
        }
        for i in range(5000)
    ]

    debut = time.perf_counter()
    resultat = max_gain_livraisons(courses)
    duree = time.perf_counter() - debut

    assert resultat > 0
    assert duree < 0.5, f"Trop lent ({duree:.2f}s) : goulot d'étranglement probable"


def test_6_verification_croisee_force_brute():
    from itertools import permutations

    def optimum_force_brute(courses: list[dict]) -> int:
        meilleur = 0
        n = len(courses)
        for taille in range(n + 1):
            for perm in permutations(range(n), taille):
                # perm[t] est exécutée à la minute t+1
                if all(courses[idx]["deadline"] >= t + 1 for t, idx in enumerate(perm)):
                    meilleur = max(meilleur, sum(courses[idx]["valeur"] for idx in perm))
        return meilleur

    random.seed(7)
    for _ in range(20):
        courses = [
            {
                "id": f"X{j}",
                "deadline": random.randint(1, 4),
                "valeur": random.randint(1, 100),
            }
            for j in range(random.randint(1, 6))
        ]
        assert max_gain_livraisons(courses) == optimum_force_brute(courses), (
            f"Divergence sur l'instance : {courses}"
        )


```