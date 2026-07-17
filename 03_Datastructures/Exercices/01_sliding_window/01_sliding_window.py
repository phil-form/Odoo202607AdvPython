import time
from collections import deque


def max_fenetre_glissante(nums: list[int], k: int):
    results = []
    indexes = deque()

    for i in range(len(nums)):
        if indexes and i > indexes[0] + k - 1:
            indexes.popleft()
        while indexes and nums[indexes[-1]] < nums[i]:
            indexes.pop()
        indexes.append(i)

        if i >= k - 1:
            results.append(nums[indexes[0]])

    return results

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