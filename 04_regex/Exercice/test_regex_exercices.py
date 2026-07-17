from regex_exercices import (
    contient_chiffre, commence_par_majuscule, valide_code_postal,
    trouve_chat, nettoyer_espaces, extraire_hashtags, extraire_dates,
    masquer_tel, extraire_paragraphes, valide_pseudo, total_facture,
    obtenir_ip_uniques, compresser_texte, evaluer_mot_de_passe,
    markdown_to_html,
)


# ------------------------- 🟥 Niveau Facile -------------------------

def test_ex1_contient_chiffre():
    assert contient_chiffre("J'ai 2 chats.") is True
    assert contient_chiffre("Le prix est de 99€.") is True
    assert contient_chiffre("Pas de chiffre ici.") is False
    assert contient_chiffre("") is False


def test_ex2_commence_par_majuscule():
    assert commence_par_majuscule("Bonjour") is True
    assert commence_par_majuscule("A") is True
    assert commence_par_majuscule("bonjour") is False
    assert commence_par_majuscule("123 Bonjour") is False
    assert commence_par_majuscule(" Bonjour") is False  # Espace au début


def test_ex3_valide_code_postal():
    assert valide_code_postal("75001") is True
    assert valide_code_postal("06000") is True
    assert valide_code_postal("7500") is False    # Trop court
    assert valide_code_postal("750012") is False  # Trop long
    assert valide_code_postal("75A01") is False   # Contient une lettre
    assert valide_code_postal("abcde") is False   # Que des lettres


def test_ex4_trouve_chat():
    assert trouve_chat("Le chat dort.") is True
    assert trouve_chat("Mon chat, il est beau.") is True
    assert trouve_chat("J'ai acheté un château.") is False  # Mot composé (début)
    assert trouve_chat("C'est un achat utile.") is False    # Mot composé (fin)
    assert trouve_chat("chats") is False                    # Pluriel (frontière brisée)


def test_ex5_nettoyer_espaces():
    assert nettoyer_espaces("Un   deux  trois") == "Un deux trois"
    assert nettoyer_espaces("Texte\navec\t\tplusieurs   espaces") == "Texte avec plusieurs espaces"
    # Les blancs de bordure deviennent UN espace (pas de strip demandé) :
    assert nettoyer_espaces("   Espace au début et à la fin   ") == " Espace au début et à la fin "
    assert nettoyer_espaces("Déjà-propre") == "Déjà-propre"


# ------------------------- 🟧 Niveau Moyen -------------------------

def test_ex6_extraire_hashtags():
    assert extraire_hashtags("J'adore le #Python !") == ["#Python"]
    assert extraire_hashtags("#Deep_Learning et #IA") == ["#Deep_Learning", "#IA"]
    assert extraire_hashtags("Pas de hashtag ici.") == []
    assert extraire_hashtags("Le symbole # tout seul") == []


def test_ex7_extraire_dates():
    texte = "Inscrit le 12/05/2023, modifié le 01/12/2025."
    assert extraire_dates(texte) == ["12/05/2023", "01/12/2025"]
    assert extraire_dates("Date invalide : 123/01/2022") == []
    assert extraire_dates("Autre format : 2026-05-28") == []


def test_ex8_masquer_tel():
    assert masquer_tel("Appelez le 0612345678") == "Appelez le [REDACTED]"
    assert masquer_tel("Fixe : 01.42.56.78.90") == "Fixe : [REDACTED]"
    assert masquer_tel("Mon num: 07-89-10-11-12") == "Mon num: [REDACTED]"


def test_ex9_extraire_paragraphes():
    html = "<p>Premier</p> de l'histoire et <p>Second</p>"
    assert extraire_paragraphes(html) == ["Premier", "Second"]
    assert extraire_paragraphes("<p></p>") == [""]  # Vide mais valide
    assert extraire_paragraphes("<div>Pas de p</div>") == []


def test_ex10_valide_pseudo():
    assert valide_pseudo("Gamer_99") is True       # 8 caractères, commence par lettre
    assert valide_pseudo("Alex") is True           # Limite basse (4)
    assert valide_pseudo("X_Ragnarok_X") is True   # Limite haute (12)
    assert valide_pseudo("123Gamer") is False      # Commence par un chiffre
    assert valide_pseudo("Ace") is False           # Trop court (3)
    assert valide_pseudo("GamerPolonais99") is False  # Trop long (15)
    assert valide_pseudo("Sniper-45") is False     # Caractère interdit (-)


# ----------------------- 🟨 Niveau Difficile -----------------------

def test_ex11_total_facture():
    f1 = "Café: 2,50€, Sandwich: 5.50 €, Dessert: 4€."
    assert total_facture(f1) == 12.0
    assert total_facture("Rien n'est payant ici.") == 0.0
    assert total_facture("Gros achat à 1250,99 €") == 1250.99


def test_ex12_obtenir_ip_uniques():
    logs = """
    192.168.1.1 - Login success
    10.0.0.254 - Bad gateway
    192.168.1.1 - Duplicate entry
    999.999.999.999 - Fausse IP sauvage
    """
    assert obtenir_ip_uniques(logs) == ["10.0.0.254", "192.168.1.1"]
    assert obtenir_ip_uniques("Aucune IP") == []


def test_ex13_compresser_texte():
    assert compresser_texte("AAABBCDDDD") == "A3B2C1D4"
    assert compresser_texte("A") == "A1"
    assert compresser_texte("AABBBBA") == "A2B4A1"  # Répétitions séparées
    assert compresser_texte("") == ""


def test_ex14_evaluer_mot_de_passe():
    # Mot de passe parfait (5/5)
    r1 = evaluer_mot_de_passe("Secr3t!_")
    assert r1["score"] == 5
    assert r1["manquants"] == []

    # Mot de passe faible : 'bobby' ne valide que la minuscule → 1/5
    r2 = evaluer_mot_de_passe("bobby")
    assert r2["score"] == 1
    assert "Au moins une majuscule" in r2["manquants"]
    assert "Au moins un chiffre" in r2["manquants"]
    assert "Au moins 8 caractères" in r2["manquants"]
    assert "Au moins un caractère spécial" in r2["manquants"]

    # Cohérence score / manquants sur un cas intermédiaire
    r3 = evaluer_mot_de_passe("Password")   # longueur ✓, min ✓, maj ✓
    assert r3["score"] == 3
    assert sorted(r3["manquants"]) == sorted(
        ["Au moins un chiffre", "Au moins un caractère spécial"]
    )
    # Invariant général
    assert r3["score"] + len(r3["manquants"]) == 5


def test_ex15_markdown_to_html():
    md = "# Titre\n## Sous-titre\nDu **gras** et un [lien](http://test.com)."
    attendu = ('<h1>Titre</h1>\n<h2>Sous-titre</h2>\n'
               'Du <strong>gras</strong> et un <a href="http://test.com">lien</a>.')
    assert markdown_to_html(md) == attendu
    # Cas isolés
    assert markdown_to_html("## seul") == "<h2>seul</h2>"
    assert markdown_to_html("pas de markdown") == "pas de markdown"
