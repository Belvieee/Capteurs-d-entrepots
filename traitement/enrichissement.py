# Fichier destiné à : Maimouna
# Rôle : récupérer la température extérieure avec l'API Open-Meteo.
# Règle : ce fichier n'importe aucun autre fichier du projet.

import pandas as pd
import requests

URL_API = "https://archive-api.open-meteo.com/v1/archive"


def appeler_meteo(latitude, longitude, date_debut, date_fin):
    """Reçoit : coordonnées et dates (texte AAAA-MM-JJ).
    Rend : un dictionnaire {date: temperature_moyenne} ou None si l'appel échoue
    ou si l'API ne renvoie rien. Vérifier status_code == 200, timeout=5."""
    pass


def enrichir(df_propre):
    """Reçoit : le DataFrame propre.
    Rend : (df, nb_appels)
    - df : le même tableau avec la colonne temp_exterieure en plus
    - nb_appels : nombre d'appels API faits (un seul par site distinct)"""
    pass


if __name__ == "__main__":
    # Teste ta partie ici avec ton propre petit exemple
    pass
