import json
import urllib.request
import urllib.error
import os
import click

DOSSIER_CACHE = "cache"
FICHIER_TABLE = os.path.join(DOSSIER_CACHE, "communes_historisees.geojson")


def get_historic_data():
    """
    get_historic_data() => fait un requete http à data.geo.admin.ch pour récupere le lien vers la liste des communes historique.
    Puis verifie que le fichier n'existe pas dans le cache avant de le télécharger et de le stocker.
    """

    url = "https://data.geo.admin.ch/api/stac/v1/collections/ch.bfs.historisierte-administrative_grenzen_k4/items/historisierte-administrative_grenzen_k4"

    with urllib.request.urlopen(url) as reponse:
        collection = json.load(reponse)

        data_url = collection["assets"][
            "historisierte-administrative_grenzen_k4_2056.geojson"
        ]["href"]

    if not os.path.exists(FICHIER_TABLE):
        os.makedirs(DOSSIER_CACHE, exist_ok=True)
        try:
            urllib.request.urlretrieve(data_url, FICHIER_TABLE)
            print("data retrieved from", data_url)
        except urllib.error.URLError:
            raise SystemExit(
                "Erreur réseau. Votre chat a-t-il mangez votre cable ethernet ? 𑄝੭"
            )


def read_cmnes_historic():
    """
    read_cmnes_historic () => appelle get_historic_data() puis ouvre le fichier dans le cache. Il crée ensuite une variable data[]
    avec "GDENR", "GDENAME", "VALIDE_FROM" et set un "VALID_TO" en fonction de "VALIDE_FROM"
    return data[] =>
    [
        {
            "GDENR": xxxx,
            "DGENAME": "xxxxx",
            "VALIDE_FROM": "yyyymmmdd"
            "VALID_TO": "yyyymmdd"
        }
    ]
    """

    get_historic_data()

    data = []

    with open(FICHIER_TABLE, encoding="utf-8") as f:
        geojson = json.load(f)

    for feature in geojson["features"]:
        if feature["properties"]["GARTE"] == 11:
            feature_stat = {
                "GDENR": feature["properties"]["GDENR"],
                "GDENAME": feature["properties"]["GDENAME"],
                "VALID_FROM": feature["properties"]["VALID_FROM"],
                "VALID_TO": feature["properties"]["VALID_TO"]
                if feature["properties"]["VALID_TO"] is not None
                else "99999999",
            }
            data.append(feature_stat)

    return data


def read_cmnes_file(file, separator, col_name):
    """
    file = string
    separator = string
    col_name = string

    lit le fichier indiqué par file selon separator et col_name
    renvoi un liste d'index

    return commune set() =>
    [
        xxxx,
        xxxx,
    ]
    """

    communes = set()

    with open(file, "r", encoding="utf-8") as f:
        header = f.readline()
        noms_col = header.strip().split(separator)
        idx_id = noms_col.index(col_name)

        for line in f:
            values = line.strip().split(separator)
            id_cmne = values[idx_id]
            if id_cmne:
                communes.add(int(id_cmne))

    return communes


def get_moments(cmnes_historic):
    """
    prend en entré cmnes_historic[] =>
    [
        {
            "GDENR": xxxx,
            "DGENAME": "xxxxx",
            "VALIDE_FROM": "yyyymmmdd"
            "VALID_TO": "yyyymmdd"
        }
    ]

    fait un set dt_from dans lequel sont stocker toutes les valeurs uniques de "VALIDE_FROM"
    puis trie le cette liste et crée ensuite une une liste moments avec dt_from et dt_to

    return moments[] = [
        {
            "dt_from": yyyymmdd,
            "dt_to": yyyymmdd
        }
    ]
    """

    dt_from = set()
    moments = []

    for cmn in cmnes_historic:
        dt_from.add(cmn["VALID_FROM"])

    dt_from = sorted(dt_from)

    for i in range(len(dt_from)):
        dt_to = dt_from[i + 1] if i + 1 < len(dt_from) else "99999999"
        moments.append({"dt_from": dt_from[i], "dt_to": dt_to})

    return moments


def nb_communne_correspondantes(cmnes, cmnes_historic, moment):
    """
    cmnes = [
        xxxx,
        xxxx,
        etc
    ]

    cmnes_historic[] =>
    [
        {
            "GDENR": xxxx,
            "DGENAME": "xxxxx",
            "VALIDE_FROM": "yyyymmmdd"
            "VALID_TO": "yyyymmdd"
        }
    ]

    moment = "yyyymmdd"

    Pour chaque commune dans commune historique, verifie si dans l'interval de moment et present dans la liste de l'utilisateur
        si oui alors incremente la variable score

    return score = int
    """

    score = 0
    for cmne in cmnes_historic:
        if cmne["VALID_FROM"] <= moment <= cmne["VALID_TO"] and cmne["GDENR"] in cmnes:
            score += 1
    return score


def print_header():
    """
    print le début du tableau de resultat.
    c'est purement esthetique
    """

    print("_____________________________________________________")
    print("| Résultat selon les periodes                        |")
    print("|====================================================|")
    print("| Date de début | Date de fin | Nombre de difference |")
    print("|===============|=============|======================|")


def print_score(dt_from, dt_to, score):
    """
    print les resultats dans un format un peu propre.
    pareil, c'est purement esthetique
    """

    print(f"|{dt_from}-------|{dt_to}-----|{score}---------------------|")


<<<<<<< HEAD
=======
def new_element(d):
    return {
        "moment": {
            "dt_from": d["moment"]["dt_from"],
            "dt_to": d["moment"]["dt_to"],
        },
        "score": d["score"],
    }


>>>>>>> develop
def fusion_moments(score_for_moments):
    data = score_for_moments = sorted(
        score_for_moments, key=lambda d: d["moment"]["dt_from"]
    )
    fusioned_cmnes = []
<<<<<<< HEAD
    element_to_add = {
        "moment": {
            "dt_from": data[0]["moment"]["dt_from"],
            "dt_to": data[0]["moment"]["dt_to"],
        },
        "score": data[0]["score"],
    }
    for d in data:
        if d["score"] != element_to_add["score"]:
            fusioned_cmnes.append(element_to_add)
            element_to_add["moment"]["dt_from"] = d["moment"]["dt_from"]
            print(fusioned_cmnes)
        element_to_add["score"] = d["score"]
        element_to_add["moment"]["dt_to"] = d["moment"]["dt_to"]
=======
    current = new_element(data[0])

    for d in data:
        if d["score"] != current["score"]:
            fusioned_cmnes.append(current)
            current = new_element(d)
        else:
            current["moment"]["dt_to"] = d["moment"]["dt_to"]
>>>>>>> develop

    return fusioned_cmnes


def comparaison_communes(cmnes, cmnes_historic, moments, number):
    """
    fait une boucle dans les moments et stock leurs score renvoyé par nb_communne_correspondantes() dans score_for_moments.
    puis tris score_for_moments et affiche le bon nombre de ligne
    """

    score_for_moments = []

    print_header()

    for moment in moments:
        score = len(cmnes) - nb_communne_correspondantes(
            cmnes, cmnes_historic, moment["dt_from"]
        )
        score_for_moments.append({"moment": moment, "score": score})

    fusioned_cmnes = fusion_moments(score_for_moments)

    fusioned_cmnes = sorted(fusioned_cmnes, key=lambda d: d["score"])
    nb_to_display = min(number, len(fusioned_cmnes))
<<<<<<< HEAD
=======
    # print(fusioned_cmnes)
>>>>>>> develop
    for i in range(nb_to_display):
        print_score(
            fusioned_cmnes[i]["moment"]["dt_from"],
            fusioned_cmnes[i]["moment"]["dt_to"],
            fusioned_cmnes[i]["score"],
        )


@click.command()
@click.argument("file")
@click.option(
    "--colonne",
    default="no_commune",
    show_default=True,
    help="Nom de la colonne qui contient les numéros OFS des communes.",
)
@click.option(
    "--separateur",
    default=";",
    show_default=True,
    help="Séparateur de colonnes du fichier (p.ex. ';', ',' ou 'tab').",
)
@click.option(
    "--nombre", default=5, show_default=True, help="Nombre de périodes à afficher."
)
def main(file, colonne, separateur, nombre):
    """
    Date_communes.py
    script pour détecter la période de validité d'une liste de commune,
    à partir de la liste complète des communes de la confédération
    """

    sep = "\t" if separateur == "tab" else separateur

    try:
        cmnes = read_cmnes_file(file, sep, colonne)
    except FileNotFoundError:
        raise SystemExit(f"Erreur: le fichier «{file}» n'existe pas.")
    except ValueError:
        raise SystemExit(
            f"Erreur: la colonne «{colonne}» n'existe pas dans «{file}». "
            "Vérifiez aussi le séparateur."
        )

    cmnes_historic = read_cmnes_historic()

    moments = get_moments(cmnes_historic)

    comparaison_communes(cmnes, cmnes_historic, moments, nombre)


if __name__ == "__main__":
    main()
