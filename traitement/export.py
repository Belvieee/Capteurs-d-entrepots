# Fichier destiné à : Yann
# Rôle : écrire rapport.csv et rapport.json.
# Règle : ce fichier n'importe aucun autre fichier du projet.

import json
import numpy as np
import pandas as pd


def convertir_pour_json(objet):
    # json ne connaît pas les types numpy ni pandas
    # cette fonction les change en types Python normaux

    # un dictionnaire : je convertis les clés et les valeurs
    if isinstance(objet, dict):
        nouveau = {}
        for cle, valeur in objet.items():
            nouveau[str(cle)] = convertir_pour_json(valeur)
        return nouveau

    # une Series pandas devient un dictionnaire
    if isinstance(objet, pd.Series):
        return convertir_pour_json(objet.to_dict())

    # un DataFrame devient une liste de dictionnaires
    if isinstance(objet, pd.DataFrame):
        return convertir_pour_json(objet.to_dict(orient="records"))

    # un tableau numpy, une liste ou un tuple : je convertis chaque élément
    if isinstance(objet, (np.ndarray, list, tuple)):
        return [convertir_pour_json(element) for element in objet]

    # un entier numpy devient un int
    if isinstance(objet, np.integer):
        return int(objet)

    # un float numpy devient un float
    # NaN n'existe pas en JSON, je mets None à la place (ça donne null)
    if isinstance(objet, (float, np.floating)):
        if np.isnan(objet):
            return None
        return float(objet)

    # un booléen numpy devient un bool
    if isinstance(objet, np.bool_):
        return bool(objet)

    # une date pandas devient du texte
    if isinstance(objet, pd.Timestamp):
        return str(objet)

    # tout le reste (texte, int, bool, None) est déjà bon
    return objet


def ecrire_csv(df, chemin):
    # j'écris le tableau sans la colonne des numéros de ligne
    df.to_csv(chemin, index=False)
    # je rends le chemin du fichier écrit
    return chemin


def ecrire_json(dictionnaire, chemin):
    # je convertis d'abord tous les types numpy et pandas
    propre = convertir_pour_json(dictionnaire)
    # ensure_ascii=False garde les accents lisibles
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(propre, fichier, indent=4, ensure_ascii=False)
    # je rends le chemin du fichier écrit
    return chemin


if __name__ == "__main__":
    # je crée un petit tableau de test
    df_test = pd.DataFrame({
        "site": ["Entrepot Ouest", "Entrepot Est"],
        "temperature_c": [22.5, 19.8],
        "temp_exterieure": [15.0, 12.5],
        "ecart": [7.5, 7.3],
    })
    # je teste l'export du CSV
    ecrire_csv(df_test, "test_rapport.csv")

    # je crée un dictionnaire de test avec des types numpy
    # pour vérifier que ça ne plante pas
    donnees_test = {
        "source": "2_releves_sites.csv",
        "lignes_lues": 311,
        "lignes_retenues": 300,
        "rejets": {
            "champ_vide": 3,
            "illisible": 2,
            "aberrant": 4,
            "doublon": 2,
        },
        "appels_api": 8,
        "resultats": {
            "ecart_moyen_par_site": df_test.groupby("site")["ecart"].mean(),
            "correlation": np.float64(0.85),
            "classement_top5": [("Entrepot Ouest", np.float64(7.5))],
            "site_mieux_isole": "Entrepot Est",
        },
    }
    # je teste l'export du JSON
    ecrire_json(donnees_test, "test_rapport.json")

    # je relis les fichiers pour vérifier qu'ils sont bien écrits
    print(pd.read_csv("test_rapport.csv"))
    with open("test_rapport.json", encoding="utf-8") as f:
        print(json.load(f))
