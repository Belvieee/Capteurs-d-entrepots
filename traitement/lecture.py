# Fichier destiné à : Brian
# Rôle : charger le CSV et l'explorer (forme, colonnes, types, valeurs manquantes).
# Règle : ce fichier n'importe aucun autre fichier du projet.

import pandas as pd

# les colonnes qui devraient être des nombres
COLONNES_NUMERIQUES = ["latitude", "longitude", "temperature"]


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

    # pour les colonnes qui devraient être des nombres,
    # je compte les valeurs pleines qu'on n'arrive pas à convertir
    non_numeriques = {}
    for col in COLONNES_NUMERIQUES:
        valeurs = df_brut[col].str.strip()
        # j'enlève les cases vides (déjà comptées dans manquants)
        valeurs = valeurs[valeurs != ""]
        # la virgule décimale (21,5) est acceptée
        valeurs = valeurs.str.replace(",", ".", regex=False)
        # si la conversion rate, la case devient vide (NaN)
        converties = pd.to_numeric(valeurs, errors="coerce")
        non_numeriques[col] = int(converties.isna().sum())

    infos = {
        "forme": forme,
        "colonnes": colonnes,
        "types": types,
        "manquants": manquants,
        "non_numeriques": non_numeriques,
    }
    return infos


if __name__ == "__main__":
    # petit test avec des données inventées
    test = pd.DataFrame([
        ["Entrepot Ouest", "47.2", "-1.5", "2026-03-01 11:00", "22.1", "C"],
        ["", "", "", "", "", ""],
        ["Depot Alpes", "45.1", "5.7", "2026-03-19 08:00", "inconnu", "C"],
        ["Entrepot Est", "", "7.7", "2026-03-08 04:00", "21,5", "C"],
        ["Entrepot Nord", "50.6", "3.0", "2026-03-02 16:00", "vingt", "C"],
    ], columns=["site", "latitude", "longitude", "horodatage", "temperature", "unite"])
    infos = explorer(test)
    print(infos)
    # attendu : non_numeriques temperature = 2 (inconnu et vingt)
    # 21,5 est valide, donc il n'est pas compté

    # test avec le vrai fichier (à lancer depuis la racine du projet)
    df = charger_csv("2_releves_sites.csv")
    print(explorer(df))