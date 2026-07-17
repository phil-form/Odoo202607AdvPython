import heapq
import random
import time
from unittest import result


def max_gain_livraisons(courses: list[dict]):
    if not courses:
        return 0

    s = sorted(courses, key=lambda c: c['deadline'])

    result = []

    for c in s:
        heapq.heappush(result, c['valeur'])
        if len(result) > c['deadline']:
            heapq.heappop(result)
        print(result)

    return sum(result)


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

test_4_melange_deadlines_et_valeurs()