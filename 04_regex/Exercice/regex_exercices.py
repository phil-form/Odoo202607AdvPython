"""
TP Regex — 15 fonctions à compléter.

Validation : python -m pytest test_regex_exercices.py -v
Rappel des idiomes :
  - validation booléenne : return re.fullmatch(...) is not None
  - mot exact : \b ... \b
  - entre délimiteurs : lazy (.+?) ou classe négative [^X]+
"""
import re


# ------------------------- 🟥 Niveau Facile -------------------------

def contient_chiffre(texte: str) -> bool:
    raise NotImplementedError


def commence_par_majuscule(texte: str) -> bool:
    raise NotImplementedError


def valide_code_postal(code: str) -> bool:
    raise NotImplementedError


def trouve_chat(texte: str) -> bool:
    raise NotImplementedError


def nettoyer_espaces(texte: str) -> str:
    raise NotImplementedError


# ------------------------- 🟧 Niveau Moyen -------------------------

def extraire_hashtags(texte: str) -> list[str]:
    raise NotImplementedError


def extraire_dates(texte: str) -> list[str]:
    raise NotImplementedError


def masquer_tel(texte: str) -> str:
    raise NotImplementedError


def extraire_paragraphes(texte: str) -> list[str]:
    raise NotImplementedError


def valide_pseudo(pseudo: str) -> bool:
    raise NotImplementedError


# ----------------------- 🟨 Niveau Difficile -----------------------

def total_facture(texte: str) -> float:
    raise NotImplementedError


def obtenir_ip_uniques(logs: str) -> list[str]:
    raise NotImplementedError


def compresser_texte(texte: str) -> str:
    raise NotImplementedError


def evaluer_mot_de_passe(password: str) -> dict:
    raise NotImplementedError


def markdown_to_html(texte: str) -> str:
    raise NotImplementedError
