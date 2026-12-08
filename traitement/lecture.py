# Fichier destiné à : Brian
# Rôle : charger le CSV et l'explorer (forme, colonnes, types, valeurs manquantes).
# Règle : ce fichier n'importe aucun autre fichier du projet.

import pandas as pd


def charger_csv(chemin):
    # je lis le fichier avec toutes les colonnes en texte
    # keep_default_na=False : pandas ne transforme pas N/A ou null en case vide
    # comme ça Ornis pourra les compter comme illisibles
    df_brut = pd.read_csv(chemin, dtype=str, keep_default_na=False)
    return df_brut


def explorer(df_brut):
    # forme = (nombre de lignes, nombre de colonnes)
    forme = df_brut.shape
    # la liste des noms de colonnes
    colonnes = list(df_brut.columns)

    # le type de chaque colonne (écrit en texte)
    types = {}
    for col in colonnes:
        types[col] = str(df_brut[col].dtype)

    # je compte les valeurs vides pour chaque colonne
    # une case vide, c'est "" ou juste des espaces
    manquants = {}
    for col in colonnes:
        vides = df_brut[col].str.strip() == ""
        manquants[col] = int(vides.sum())

    infos = {
        "forme": forme,
        "colonnes": colonnes,
        "types": types,
        "manquants": manquants,
    }
    return infos


if __name__ == "__main__":
    # petit test avec des données inventées
    test = pd.DataFrame([
        ["Entrepot Ouest", "47.2", "-1.5", "2026-03-01 11:00", "22.1", "C"],
        ["", "", "", "", "", ""],
        ["Depot Alpes", "45.1", "5.7", "2026-03-19 08:00", "inconnu", "C"],
        ["Entrepot Est", "", "7.7", "2026-03-08 04:00", "21.1", "C"],
    ], columns=["site", "latitude", "longitude", "horodatage", "temperature", "unite"])
    infos = explorer(test)
    print(infos)
    # attendu : forme (4, 6) et manquants : site 1, latitude 2, longitude 1,
    # horodatage 1, temperature 1, unite 1