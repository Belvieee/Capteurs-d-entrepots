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

    parametres = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": date_debut,
        "end_date": date_fin,
        "daily": "temperature_2m_mean",
        "timezone": "Europe/Paris",
    }

    try:
        reponse = requests.get(URL_API, params=parametres, timeout=5)
    except requests.RequestException:
        return None  # pas de réseau, timeout, etc.

    if reponse.status_code != 200:
        return None

    donnees = reponse.json()
    daily = donnees.get("daily")
    if not daily:
        return None  # l'API répond mais ne renvoie rien

    dates = daily.get("time", [])
    temperatures = daily.get("temperature_2m_mean", [])

 # L'API renvoie deux listes (dates et températures) : on les met en paires
 # avec zip, et on garde seulement les jours où la température existe
    meteo = {}
    for date, temp in zip(dates, temperatures):
        if temp is not None:
            meteo[date] = temp

    if not meteo:
        return None
    return meteo


def enrichir(df_propre):
    """Reçoit : le DataFrame propre.
    Rend : (df, nb_appels)
    - df : le même tableau avec la colonne temp_exterieure en plus
    - nb_appels : nombre d'appels API faits (un seul par site distinct)"""
    pass


if __name__ == "__main__":
    # Teste ta partie ici avec ton propre petit exemple
    pass
