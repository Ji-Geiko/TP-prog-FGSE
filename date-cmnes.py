"""
Date-cmnes.py
script pour détecter la période de validité d'une liste de commune,
à partir de la liste complète des communes de la confédération
"""

import json
from urllib.request import urlopen
import os


def get_cmnes_historic():

    DOSSIER_CACHE = "cache"
    FICHIER_TABLE = os.path.join(DOSSIER_CACHE, "communes_historisees.geojson")

    # URL du fichier à télécharger (extrait du STAC):
    url = "https://data.geo.admin.ch/api/stac/v1/collections/ch.bfs.historisierte-administrative_grenzen_k4/items/historisierte-administrative_grenzen_k4"

    if not os.path.exists(FICHIER_TABLE):
        os.makedirs(DOSSIER_CACHE, exist_ok=True)
        urlretrieve(url, FICHIER_TABLE)


def read_cmnes_file(file, separator, col_name):
    communes = set()

    with open(file, "r", encoding="utf-8") as f:
        header = f.readline()
        noms_col = header.strip().split(separator)
        idx_id = noms_col.index(col_name)

        for line in f:
            values = line.strip().split(separator)
            id_cmne = values[idx_id]
            communes.add(int(id_cmne))

    return communes


"""

def nb_communne_correspondantes(extrait, all, moments):
    score = 0
    for cmne in all:
        id_cmne, dt_from, dt_to = cmne
        if dt_from <= m <= dt_to and id_cmne in extrait:
            score += 1
    return score


def cmnes_correspondance(cmnes, cmnes_historic):
    # pour tout moment dans le temps, combien de communes de cmnes se trouvent dans cmnes_historic
    # "tout moment dans le temps" -> valid_from + NULL
    for m0, m1 in zip(moments_from, moments_to):
        score = nb_communne_correspondantes(cmnes, cmnes_historic, m0)
        print(m0, m1, len(cmnes) - score)

"""


def main():
    cmnes = read_cmnes_file("./liste_a.csv", ";", "no_commune")
    cmnes_historic = []


if __name__ == "__main__":
    main()
