# date_communes

Ceci est un outil qui trie donne la periode de validité d'un liste de commune suisse.

https://github.com/Ji-Geiko/TP-prog-FGSE/

## Installation
modules nécessaire:
click
  ```bash
  #conda
  conda install click
  
  #pip
  pip install click
  ```

## Utilisation
python dates_communes.py [OPTIONS] FILE

Options:
  --colonne TEXT     Nom de la colonne qui contient les numéros OFS des
                     communes.  [default: no_commune]
  --separateur TEXT  Séparateur de colonnes du fichier (p.ex. ';', ',' ou
                     'tab').  [default: ;]
  --nombre INTEGER   Nombre de périodes à afficher.  [default: 5]

### exemple
#### liste_a.csv
```bash
python dates_communes.py ./liste_a.csv --separateur ';' --nombre 10
```
| Résultat selon les periodes                        |
|====================================================|
| Date de début | Date de fin | Nombre de difference |
|===============|=============|======================|
|19590101-------|19610101-----|0---------------------|
|19610101-------|19610401-----|1---------------------|
|19610401-------|19620101-----|2---------------------|
|19580101-------|19590101-----|3---------------------|
|19570101-------|19580101-----|4---------------------|
|19620101-------|19630101-----|4---------------------|
|19630101-------|19630524-----|4---------------------|
|19560101-------|19570101-----|5---------------------|
|19630524-------|19640101-----|5---------------------|
|19640101-------|19640310-----|6---------------------|
#### liste_b
```bash
python dates_communes.py ./liste_b.tsv --separateur tab --nombre 10 --colonne BFS_NR
```
__________________________________________________
| Résultat selon les periodes                        |
|====================================================|
| Date de début | Date de fin | Nombre de difference |
|===============|=============|======================|
|20160701-------|20170101-----|0---------------------|
|20170101-------|20170402-----|0---------------------|
|20170402-------|20180101-----|0---------------------|
|20180101-------|20180401-----|0---------------------|
|20180401-------|20190101-----|0---------------------|
|20190101-------|20200101-----|0---------------------|
|20200101-------|20201001-----|0---------------------|
|20201001-------|20201018-----|0---------------------|
|20201018-------|20210101-----|0---------------------|
|20130101-------|20130414-----|1---------------------|

#### liste_c
```bash
python dates_communes.py liste_c.csv --separateur "," --colonne gemeinde_id --nombre 10
```

_____________________________________________________
| Résultat selon les periodes                        |
|====================================================|
| Date de début | Date de fin | Nombre de difference |
|===============|=============|======================|
|20160101-------|20160410-----|2---------------------|
|20160410-------|20160701-----|2---------------------|
|20160701-------|20170101-----|2---------------------|
|20140101-------|20140501-----|5---------------------|
|20140501-------|20150101-----|5---------------------|
|20150101-------|20160101-----|5---------------------|
|20060101-------|20060129-----|6---------------------|
|20060129-------|20060701-----|6---------------------|
|20060701-------|20060901-----|6---------------------|
|20060901-------|20061022-----|6---------------------|

## Fonctionnement
Les données viennent de l'API de la confédération: data.geo.admin.ch . Elles sont stockée dans le dossier cache.

Le score est calculé en faisant la taille de la liste donnée par l'utilisateur - le nombre de communes qui correspondent.

Les periodes sont afficher au format yyyymmdd (20051111 -> 11 novembre 2005). Elles sont calculé en prenant comme l'interval entre deux dates "VALIDE_FROM". Ainsi chaque période correspond à un état des communes suisse.
## Tests effectués
Les commandes testées (fichiers d'exemple, cas d'erreur) et leur résultat.

## Limites connues
Ce script ne regroupe pas les moments ayants les mêmes score ensemble. -> work in progress
Ce script ne peut pas prendre en entré un fichier qui n'est pas csv(ou format proche). Ce qui fait qu'on ne peut pas lui passer un JSON ou autre format different.

## Source des données
Office fédéral de la statistique (OFS), Limites administratives généralisées K4,
historisées, data.geo.admin.ch; conditions d'utilisation opendata.swiss.

## Outils d'IA utilisés
Aucun.
Fuck AI
