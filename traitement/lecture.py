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


if __name__ == "__main__":
    # test avec le vrai fichier (à lancer depuis la racine du projet)
    df = charger_csv("2_releves_sites.csv")
    print(df.shape)
    print(df.head())