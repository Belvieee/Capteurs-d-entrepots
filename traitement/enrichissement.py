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
    df = df_propre.copy() # On travaille sur une copie pour ne pas abîmer le tableau d'origine

    # date seule (AAAA-MM-JJ) pour apparier avec la météo journalière
    df["date_jour"] = pd.to_datetime(df["horodatage"]).dt.strftime("%Y-%m-%d")

    # Ce dictionnaire va garder la météo de chaque site : {site: météo}
    meteo_par_site = {}
    nb_appels = 0
    # Je regroupe les lignes par site pour chaque site on pose une seule question à l'API
    for site, groupe in df.groupby("site"):
        latitude = groupe["latitude"].iloc[0]
        longitude = groupe["longitude"].iloc[0]
        date_debut = groupe["date_jour"].min()
        date_fin = groupe["date_jour"].max()
        # Je demande la météo de ce site et on la range dans le dictionnaire
        meteo_par_site[site] = appeler_meteo(latitude, longitude, date_debut, date_fin)
        nb_appels += 1 # on compte l'appel qu'on vient de faire
    # Maintenant je regarde chaque relevé ligne par ligne pour trouver la température extérieure qui correspond à son site et à son jour
    temperatures = []
    for site, date in zip(df["site"], df["date_jour"]):
        meteo = meteo_par_site.get(site)
        if meteo is None:
            temperatures.append(None)  # appel échoué : valeur manquante
        else:
            temperatures.append(meteo.get(date))

    df["temp_exterieure"] = temperatures
    df = df.drop(columns=["date_jour"])

    return df, nb_appels
    
if __name__ == "__main__":
     # Je teste la fonction enrichir avec un petit exemple
     exemple = pd.DataFrame({
        "site": ["entrepot ouest", "entrepot ouest", "entrepot nord"],
        "latitude": [47.2184, 47.2184, 48.8566],
        "longitude": [-1.5536, -1.5536, 2.3522],
        "horodatage": ["2026-03-01 11:00", "2026-03-02 15:00", "2026-03-01 09:00"],
        "temperature_c": [22.1, 21.5, 19.0],
    })
resultat, appels = enrichir(exemple)
print(resultat)
print("Appels API :", appels)

