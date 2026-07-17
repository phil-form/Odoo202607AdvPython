"""
TP Regex — 15 fonctions à compléter.

Validation : python -m pytest test_regex_exercices.py -v
Rappel des idiomes :
  - validation booléenne : return re.fullmatch(...) is not None
  - mot exact : \b ... \b
  - entre délimiteurs : lazy (.+?) ou classe négative [^X]+
"""
import re
from multiprocessing import process


# ------------------------- 🟥 Niveau Facile -------------------------

def contient_chiffre(texte: str) -> bool:
    return re.search(r'\d', texte) is not None


def commence_par_majuscule(texte: str) -> bool:
    return re.match(r'[A-Z]', texte) is not None


def valide_code_postal(code: str) -> bool:
    return re.fullmatch(r'\d{5}', code) is not None


def trouve_chat(texte: str) -> bool:
    return re.search(r'\bchat\b', texte) is not None


def nettoyer_espaces(texte: str) -> str:
    return re.sub(r'\s+', ' ', texte)


# ------------------------- 🟧 Niveau Moyen -------------------------

def extraire_hashtags(texte: str) -> list[str]:
    return re.findall(f"#\w+", texte)


def extraire_dates(texte: str) -> list[str]:
    pattern = r'\b(?:0[1-9]|[12]\d|3[01])/(?:0[0-9]|1[0-2])/\d{4}\b'
    return re.findall(pattern, texte)


def masquer_tel(texte: str) -> str:
    return re.sub(r'\b(?:\d{2}[.\-\s]?){4}\d{2}\b', '[REDACTED]', texte)


def extraire_paragraphes(texte: str) -> list[str]:
    return re.findall(r'<p>(.*?)</p>', texte)


def valide_pseudo(pseudo: str) -> bool:
    return re.fullmatch(r'[a-zA-Z]\w{3,11}', pseudo) is not None


# ----------------------- 🟨 Niveau Difficile -----------------------

def total_facture(texte: str) -> float:
    prices = re.findall(r"\d+(?:[.,]\d+)?(?=\s?€)", texte)
    return sum(float(p.replace(',', '.'))  for p in prices)


def obtenir_ip_uniques(logs: str) -> list[str]:
    bloc = r'(?:25[0-5]|2[0-4]\d|[01]?\d?\d?)'
    pattern = rf'(?<![\d.])(?:{bloc}\.){{3}}{bloc}(?![\d.])'
    return sorted(set(re.findall(pattern, logs)))


def compresser_texte(texte: str) -> str:
    return re.sub(r'([A-Za-z])\1*',
                    lambda m: m.group()[0] + str(len(m.group())),
                    texte
                  )

PASSWORD_CHECK = [
    (r'.{8,}', "Au moins 8 caractères"),
    (r'[A-Z]', "Au moins une majuscule"),
    (r'[a-z]', "Au moins une minuscule"),
    (r'\d', "Au moins un chiffre"),
    (r'[-+!*@#$%^&_]', "Au moins un caractère spécial")
]

def evaluer_mot_de_passe(password: str) -> dict:
    manquants = [
        label for pattern, label in PASSWORD_CHECK if re.search(pattern, password) is None
    ]
    return {
        "score": len(PASSWORD_CHECK) - len(manquants),
        "manquants": manquants
    }


def markdown_to_html(texte: str) -> str:
    texte = re.sub(r'^\s*## (.+)$', r'<h2>\1</h2>', texte, flags=re.MULTILINE)
    texte = re.sub(r'^\s*# (.+)$', r'<h1>\1</h1>', texte, flags=re.MULTILINE)
    texte = re.sub(r'\*\*(.+)\*\*', r'<strong>\1</strong>', texte)
    texte = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', texte)

    return texte
