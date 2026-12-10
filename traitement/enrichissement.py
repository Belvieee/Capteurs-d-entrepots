# Fichier destiné à : Maimouna
# Rôle : récupérer la température extérieure avec l'API Open-Meteo.
# Règle : ce fichier n'importe aucun autre fichier du projet.

import pandas as pd
import requests

# l'adresse de l'API (archive météo, publique, sans clé)
URL_API = "https://archive-api.open-meteo.com/v1/archive"


def appeler_meteo(latitude, longitude, date_debut, date_fin):
    # je reçois les coordonnées et deux dates (texte AAAA-MM-JJ)
    # je rends un dictionnaire {date: température moyenne}
    # ou None si l'appel échoue ou si l'API ne renvoie rien

    # les paramètres qu'on envoie à l'API
    parametres = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": date_debut,
        "end_date": date_fin,
        "daily": "temperature_2m_mean",
        "timezone": "Europe/Paris",
    }

    # timeout=5 : sans ça, un réseau lent bloque le programme sans rien afficher
    try:
        reponse = requests.get(URL_API, params=parametres, timeout=5)
    except requests.RequestException:
        return None  # pas de réseau, timeout, etc.

    # je vérifie que l'API a bien répondu avant de lire la réponse
    if reponse.status_code != 200:
        return None

    # si la réponse n'est pas du JSON, je rends None au lieu de planter
    try:
        donnees = reponse.json()
    except ValueError:
        return None
    daily = donnees.get("daily")
    if not daily:
        return None  # l'API répond mais ne renvoie rien

    dates = daily.get("time", [])
    temperatures = daily.get("temperature_2m_mean", [])

    # l'API renvoie deux listes (dates et températures)
    # je les mets en paires avec zip
    # et je garde seulement les jours où la température existe
    meteo = {}
    for date, temp in zip(dates, temperatures):
        if temp is not None:
            meteo[date] = temp

    # si je n'ai gardé aucun jour, je rends None
    if not meteo:
        return None
    return meteo


def enrichir(df_propre):
    # je reçois le tableau propre
    # je rends (df, nb_appels) : le tableau avec la colonne temp_exterieure
    # en plus, et le nombre d'appels faits (un seul par site)

    # je travaille sur une copie pour ne pas abîmer le tableau d'origine
    df = df_propre.copy()

    df["date_jour"] = pd.to_datetime(df["horodatage"]).dt.strftime("%Y-%m-%d")

    # ce dictionnaire garde la météo de chaque site : {site: météo}
    meteo_par_site = {}
    nb_appels = 0
    # je regroupe les lignes par site
    # comme ça je pose une seule question à l'API pour chaque site
    for site, groupe in df.groupby("site"):
        latitude = groupe["latitude"].iloc[0]
        longitude = groupe["longitude"].iloc[0]
        date_debut = groupe["date_jour"].min()
        date_fin = groupe["date_jour"].max()
        # je demande la météo de ce site et je la range dans le dictionnaire
        meteo_par_site[site] = appeler_meteo(latitude, longitude, date_debut, date_fin)
        # je compte l'appel que je viens de faire
        nb_appels += 1

    # maintenant je regarde chaque relevé, ligne par ligne
    # pour trouver la température extérieure de son site et de son jour
    temperatures = []
    for site, date in zip(df["site"], df["date_jour"]):
        meteo = meteo_par_site.get(site)
        if meteo is None:
            temperatures.append(None)  # l'appel a échoué : valeur manquante
        else:
            temperatures.append(meteo.get(date))

    # to_numeric change les None en NaN, même si tous les appels ont échoué comme ça analyse.py ne plante pas
    df["temp_exterieure"] = pd.to_numeric(temperatures, errors="coerce")
    
    df = df.drop(columns=["date_jour"])

    return df, nb_appels
    
if __name__ == "__main__":
    # Je teste la fonction enrichir avec des exemples
    # Test 1 : enrichir() avec 3 lignes et 2 sites (dates en texte)
    exemple = pd.DataFrame({
        "site": ["entrepot ouest", "entrepot ouest", "entrepot nord"],
        "latitude": [47.2184, 47.2184, 48.8566],
        "longitude": [-1.5536, -1.5536, 2.3522],
        "horodatage": ["2026-03-01 11:00", "2026-03-02 15:00", "2026-03-01 09:00"],
        "temperature_c": [22.1, 21.5, 19.0],
    })
    resultat, appels = enrichir(exemple)
    print("Test 1 :")
    print(resultat)
    print("Appels API :", appels)

    # Test 2 : enrichir() avec 3 lignes et 2 sites (dates en datetime)
    df_test = pd.DataFrame({
        "site": ["Entrepot Ouest", "Entrepot Ouest", "Depot Alpes"],
        "latitude": [47.2184, 47.2184, 45.1885],
        "longitude": [-1.5536, -1.5536, 5.7245],
        "horodatage": pd.to_datetime(["2026-03-01 11:00", "2026-03-02 21:00", "2026-03-06 04:00"]),
        "temperature_c": [22.1, 20.7, 16.7],
    })
    resultat, nb = enrichir(df_test)
    print("Test 2 :")
    print(resultat)
    print(nb)