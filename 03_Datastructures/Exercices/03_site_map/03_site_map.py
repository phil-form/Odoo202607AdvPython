import io
import sys
import time

def generer_sitemap_arbre(relations: dict[int, int]):
    buffer = io.StringIO()

    dp = {}

    for key in sorted(relations):
        parent = relations.get(key)

        if not parent: # 0 -> not 0 = True == not None
            dp[key] = str(key)
        else:
            dp[key] = f"{dp[parent]} -> {key}"

        print(dp)

        buffer.write(f"[{key}] {dp[key]}\n")

    return buffer.getvalue()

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

test_1_exemple_de_l_enonce()