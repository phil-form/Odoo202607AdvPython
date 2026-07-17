# TP Regex — 15 exercices en 3 niveaux

Compléter les fonctions dans `regex_exercices.py`. Validation :

```bash
python -m pytest test_regex_exercices.py -v
```

---

## 🟥 Niveau Facile : validation et recherche basique

### Exercice 1 : Le Détective de Chiffres
`contient_chiffre(texte)` renvoie `True` si le texte contient au moins un chiffre, `False` sinon.

### Exercice 2 : Alerte Majuscules
`commence_par_majuscule(texte)` vérifie si la chaîne commence par une lettre majuscule (`A-Z`).

### Exercice 3 : Le Code Postal
`valide_code_postal(code)` : exactement 5 chiffres consécutifs, rien d'autre. Exemple : `75001`.

### Exercice 4 : Les Chercheurs d'Or — le mot exact
`trouve_chat(texte)` renvoie `True` si le mot exact `"chat"` est présent — mais `False` pour `"château"`, `"achat"` ou `"chats"`.

### Exercice 5 : Nettoyage d'Espaces
`nettoyer_espaces(texte)` remplace tout bloc de blancs consécutifs (espaces, tabulations, sauts de ligne) par **un seul espace**. Les blancs en bordure deviennent donc un espace simple (pas de `.strip()` demandé).

---

## 🟧 Niveau Moyen : extraction et manipulation

### Exercice 6 : Vol d'Identifiants
`extraire_hashtags(texte)` récupère tous les hashtags : `#` suivi de lettres, chiffres ou underscores. `"#Python et #Deep_Learning !"` → `['#Python', '#Deep_Learning']`. Un `#` seul ne compte pas.

### Exercice 7 : Le Format de Date
`extraire_dates(texte)` trouve toutes les dates **valides** au format `JJ/MM/AAAA` (jour 01-31, mois 01-12). `123/01/2022` ne doit pas matcher.

### Exercice 8 : Masquage de Données — RGPD
`masquer_tel(texte)` remplace les numéros français à 10 chiffres par `[REDACTED]`. Séparateurs possibles : rien, espaces, points ou tirets (`06 12 34 56 78`, `06-12-34-56-78`, `0612345678`).

### Exercice 9 : Le piège du HTML — lazy quantifiers
`extraire_paragraphes(texte)` renvoie la liste du contenu des balises `<p>`. Sur `"<p>Premier</p> et <p>Second</p>"` → `['Premier', 'Second']`. Attention au greedy !

### Exercice 10 : Validation de Pseudo de Gamer
`valide_pseudo(pseudo)` : commence par une lettre ; lettres, chiffres, underscores ; 4 à 12 caractères au total.

---

## 🟨 Niveau Difficile : regex & algorithmique

*La regex ne fera pas tout : `finditer`, `sub` avec callback, ou une boucle sur les résultats.*

### Exercice 11 : L'Extracteur de Prix
`total_facture(texte)` extrait tous les prix en euros (`12.50€`, `49€`, `120,75 €`) et renvoie la somme en `float`. Indice : harmoniser les virgules en points avant conversion.

### Exercice 12 : Analyseur de logs et IP uniques
`obtenir_ip_uniques(logs)` extrait les IPv4 **valides** (chaque bloc entre 0 et 255 — `999.999.999.999` est à rejeter) et renvoie la liste **triée** des IP **uniques**.

### Exercice 13 : Le Compresseur de Texte — Run-Length Encoding
`compresser_texte(texte)` : `"AAABBCDDDD"` → `"A3B2C1D4"`. Indice : `re.sub()` avec callback + backreference `\1`.

### Exercice 14 : Validateur de Mot de Passe Complexe
Plutôt que la regex magique du cours, `evaluer_mot_de_passe(password)` utilise 5 petites regex pour vérifier 5 critères : **longueur ≥ 8**, **une minuscule**, **une majuscule**, **un chiffre**, **un caractère spécial** (`-+!*@#$%^&`). Retourne `{"score": <critères validés, 0-5>, "manquants": [<libellés des critères ratés>]}` avec les libellés exacts : `"Au moins 8 caractères"`, `"Au moins une minuscule"`, `"Au moins une majuscule"`, `"Au moins un chiffre"`, `"Au moins un caractère spécial"`.

### Exercice 15 : Le Markdown vers HTML — le boss de fin
`markdown_to_html(texte)` convertit :
- `# Titre` → `<h1>Titre</h1>` ; `## Sous-titre` → `<h2>Sous-titre</h2>` (en début de ligne) ;
- `**texte**` → `<strong>texte</strong>` ;
- `[Google](https://google.com)` → `<a href="https://google.com">Google</a>`.

Réfléchir à l'**ordre** des substitutions (`##` avant `#`...) et au flag `re.MULTILINE`.
