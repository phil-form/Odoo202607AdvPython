# 4. Expression Régulière.

## 1) Le module RE & les raw strings

```python
import re # -> importer le module d'expression régulière

normal_str = "\\d"
pattern = r"\d" # Permet d'éviter de devoir échaper tous les charactères spéciaux.
```

## 2) Les fonctions principales

| Fonctions | Role                                                   | Retour |
|-|--------------------------------------------------------|-|
| re.match(pattern, str) | Correspondance *au début* de la chaine                 | Match ou None |
| re.fullmatch(pattern, str) | La chaine entière doit correspondre à la regex         | Match ou None | 
| re.search(p, s) | permet de récuper la première occurence dans la chaine | Match ou None |
| re.findall(p, s) | Permet de récupérer toutes les occurences dans la chaine | list |
| re.finditer(p, s) | Comme findall, mais retourne un iterateur de Match | iterrator |
| re.sub(p, r, s) | Remplacer toutes les occurences d'une regex par une chaine r | Nouvelle str |


## 3. Classes de caractères 

| Regex  | Signification                                                                      |
|--------|-------------------------------------------------------------------------------------|
| .      | N'importe quel caractère (sauf \n)                                                  |
| a      | un caractère seul (ici a)                                                           |
| [abc]  | un caractère qui est soit a b ou c                                                  |
| [a-e]  | un caractère qui est n'importe le quel entre a et e (borne comprises)               |
| [1-9]  | un chiffre de 1 à 9                                                                 |
| [^7-9] | pas un chiffre de 7 à 9                                                             |
| \d     | n'importe quel chiffre                                                              | 
| \w     | n'importe quel lettre (sauf retour à la ligne et les espaces) comprends aussi les _ |
| \s     | un espaces, \t, \n, \r                                                              |
| \D     | l'inverse de \d                                                                     |
| \W     | l'inverse de \W                                                                     |
| \s     | l'inverse de \S                                                                     |

Exemples :
- [a-zA-Z0-9] : n'importe quel caractère de a à z de A à Z et de 0 à 9
- [\w\d] : pareil mais comprends aussi les _
- [a-z]+@test.com : ici au moins 1 caractère entre a et z suivit de @test.com

## 4. Quantificateur 

| regex | Signification |
|-|-|
| * | de 0 à n le parterne qui précède | 
| ? | 0 ou 1 fois le parterne qui précède | 
| + | de 1 à n  fois le parterne qui précède |
| +? | de 1 à n fois le parterne qui précède, mais en prenant la solution la plus courte |
| {2,3} | 2 où 3 fois le parterne qui précède |
| {2,} | 2 à n fois le parterne qui précède |

- ([a-z0-9]+\.)*[a-z0-9]+@(test.com|test.be) : ici j'accepte uniquement les address mail contenant des caractères 
de a à z et 0 à 9, les bloques peuvent être séparé par des points, et j'oblige l'utilisation de test.com ou test.be.
- ([a-z0-9]+\.){0,5}[a-z0-9]+@(test.com|test.be) : même chose mais ici j'oblige un maximum de 6 parties séparées par des points.
- ([a-z0-9]+\.){0,5}[a-z0-9]+@(\.dev)?(test.com|test.be) : même chose mais ici je peux aussi avoir optionnelement les domaines
.dev.test.com et .dev.test.be

## 5. Ancres et frontières 

| Regex | Signification                                                                                   |
|-|--------------------------------------------------------------------------------------------------|
| ^ | début de ligne (le caractère qui suit doit impérativement être le premier caractère de la ligne) |
| $ | fin de ligne (le caractère qui suit doit impérativement être le dernier caractère de la ligne)   |
| \b | Frontière e.g. \bchat\b -> va prendre chat mais pas chateau ou achat |

- ^([a-z0-9]+\.){0,5}[a-z0-9]+@(\.dev)?(test.com|test.be)$

## 6. Groupes de capture 

| regex | Signification |
|-|-|
| (...) | Groupe capturant -> m.group(1) pour récupérer le group. ou d'utiliser \1 dans le remplacement |
| (?:...) | Groupe  non capturant (juste pour regrouper des éléments de ma regex ensemble |
| (?P<nom>...) | Groupe nomé |
| \1 | référence au groupe |

```shell
sed -E -i 's/^([a-z]+)\.([a-z]+)(@(?:\.dev)?(?:test\.com|test\.be))$/\2.\1\3/' emails.txt   
```

## 7. Assertions conditionnelles (Lookaround)

| regex    | Signification                              |
|----------|--------------------------------------------|
| (?=...)  | Lookahead -> suivi par ...                 |
| (?!...)  | Lookahead négatif -> pas suivi par ...     |
| (?<=...) | Lookabehind -> précédé par ...             |
| (?<!...) | Lookabehind négatif -> pas précédé par ... |

```python
import re

re.findall(r'\d+(?=\s?€)', 'Café 3€, Thé 3€, eau 0 €')
```

## 8. Flags

```python
import re

re.IGNORECASE   # insensible à la casse
re.MULTILINE    # ^ et $ s'applique ligne par ligne
re.DOTALL       # . match aussi les \n

print(re.findall(r'python', 'Python est un chouette language!'))
print(re.findall(r'python', 'Python est un chouette language!', re.IGNORECASE))
```

## 9. Compilation

```python
import re

logs = """
192.163.25.3
125.25.36.3
1.1.1.1
8.8.8.8
"""

PATTERN_IP = re.compile(r'(?:\d{1,3}\.){3}\d{1,3}')
PATTERN_IP.findall(logs)
```





