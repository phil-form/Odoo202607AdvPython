## Énoncé : Le Compilateur de Sitemap Géant ($O(N \log N)$ + Écriture Stream)

### Contexte

Tu développes un moteur de rendu de sitemap pour un site e-commerce qui possède des millions de pages. Chaque page a un identifiant unique (un entier) et pointe vers une page parente.

On te donne un dictionnaire de relations directes : `{id_page: id_parent}`.
La page racine a pour parent `0`.

### Objectif

Tu dois générer le fil d'Ariane (le chemin complet depuis la racine) pour **chaque page**, et écrire ce résultat dans une seule chaîne de caractères brute.
Le format de chaque ligne doit être :
`[ID_PAGE] racine -> ... -> parent_proche -> ID_PAGE`

**La contrainte de difficulté :**

1. Tu dois générer ce rapport **trié par ID de page croissant**.
2. Les pages ne sont pas données dans l'ordre dans l'input.
3. **Interdiction** de générer les chaînes de caractères de chaque fil d'Ariane à l'avance pour les stocker dans une liste (Memory Limit Exceeded). Tu dois calculer le chemin et **l'écrire immédiatement dans le buffer `StringIO**` au moment où tu traites la page dans ton ordre de tri.
4. Pour éviter un coût de calcul en $O(N^2)$ lors de la remontée des arbres (si l'arbre est très profond), tu vas devoir utiliser de la **mémoisation** ou de la programmation dynamique pour ne pas recalculer les chemins des parents déjà visités.

---

### Prototype de la fonction

```python
import io

def generer_sitemap_arbre(relations: dict[int, int]) -> str:
    """
    Génère un sitemap trié par ID de page.
    Utilise StringIO pour l'écriture et la programmation dynamique/mémoisation
    pour ne pas exploser le temps de calcul de l'arborescence.
    
    :param relations: Dictionnaire {id_page: id_parent}
    :return: Une chaîne de caractères géante
    """
    buffer = io.StringIO()
    
    # À toi de jouer :
    # 1. Comment remonter efficacement à la racine sans recalculer 100x le même chemin ?
    # 2. Comment écrire proprement dans le buffer au fur et à mesure du tri ?
    
    return buffer.getvalue()

```

---

### Exemple de comportement attendu

```python
# Exemple d'arbre :
#        0 (racine virtuelle)
#        │
#        1 (accueil)
#       ╱ ╲
#      10  20 (catégories)
#      │
#     100 (produit)

relations_test = {
    100: 10,
    10: 1,
    1: 0,
    20: 1
}

print(generer_sitemap_arbre(relations_test))
# Sortie attendue (triée par ID de page) :
# [1] 1
# [10] 1 -> 10
# [20] 1 -> 20
# [100] 1 -> 10 -> 100

```

---

### Suite de Tests & Benchmark (Le Juge de Paix)

Ce test génère une **chaîne de pages ultra-profonde** (une ligne droite de 20 000 pages de profondeur) puis un arbre large de **100 000 pages**.

* Si tu n'utilises pas `StringIO`, la concaténation finale va freeze.
* Si tu n'utilises pas de **mémoisation** pour les chemins de l'arbre, la récursion ou la boucle de remontée va mettre plusieurs minutes (Complexité $O(N^2)$ sur la chaîne profonde).
* Avec un algo optimisé ($O(N \log N)$ pour le tri + $O(N)$ pour l'arbre grâce à la mémoire) + `StringIO`, ça prend **moins de 0.3 seconde**.

```shell
python -m pytest test_site_map.py -v
```

```python
import sys
import time

from site_map import generer_sitemap_arbre

# Au cas où une approche récursive mémoïsée serait choisie :
sys.setrecursionlimit(100_000)


def test_1_exemple_de_l_enonce():
    relations = {100: 10, 10: 1, 1: 0, 20: 1}
    attendu = "[1] 1\n[10] 1 -> 10\n[20] 1 -> 20\n[100] 1 -> 10 -> 100"
    assert generer_sitemap_arbre(relations).strip() == attendu


def test_2_arbre_vide():
    assert generer_sitemap_arbre({}).strip() == ""


def test_3_racine_seule():
    assert generer_sitemap_arbre({1: 0}).strip() == "[1] 1"


def test_4_tri_par_id():
    relations = {30: 5, 12: 5, 5: 0}
    lignes = generer_sitemap_arbre(relations).strip().split("\n")
    ids = [int(ligne.split("]")[0][1:]) for ligne in lignes]
    assert ids == sorted(ids) == [5, 12, 30]


def test_5_performance_haute_volumetrie():
    NB_PAGES = 60_000
    PROFONDEUR = 8_000
    gros_arbre = {}

    # 1. Branche ultra-profonde (pire cas pour la remontée)
    for i in range(1, PROFONDEUR):
        gros_arbre[i] = i - 1 # 7999 -> 7998 -> ... -> 1 -> 0

    # 2. Le reste, éclaté
    for i in range(PROFONDEUR, NB_PAGES + 1):
        gros_arbre[i] = (i % 1000) + 1

    debut = time.perf_counter()
    resultat = generer_sitemap_arbre(gros_arbre)
    duree = time.perf_counter() - debut

    lignes = resultat.strip().split("\n")
    assert len(lignes) == NB_PAGES, f"Nombre de lignes incorrect : {len(lignes)}"
    assert lignes[0] == "[1] 1", f"Première ligne fausse : {lignes[0]}"
    assert lignes[9] == "[10] 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10", (
        "Le chemin profond est faux"
    )
    assert duree < 1.0, (
        f"Trop lent ({duree:.2f}s) ! Goulot d'étranglement dans la logique "
        "d'arbre (mémoïsation ?) ou de chaîne (StringIO ?)."
    )


```