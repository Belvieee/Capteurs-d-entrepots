# Fichier destiné à : Brian
# Rôle : charger le CSV et l'explorer (forme, colonnes, types, valeurs manquantes).
# Règle : ce fichier n'importe aucun autre fichier du projet.

import pandas as pd


def charger_csv(chemin):
    """Reçoit : le chemin du fichier CSV (texte).
    Rend : un DataFrame brut, toutes les colonnes lues en texte (dtype=str)."""
    pass


def explorer(df_brut):
    """Reçoit : le DataFrame brut.
    Rend : un dictionnaire avec les clés
    "forme" (lignes, colonnes), "colonnes" (liste), "types" (colonne -> type),
    "manquants" (colonne -> nombre de valeurs vides)."""
    pass


if __name__ == "__main__":
    # Teste ta partie ici avec ton propre petit exemple
    pass
