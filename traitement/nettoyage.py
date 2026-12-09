# Fichier destiné à : Ornis
# Rôle : normaliser le texte, nettoyer, valider et compter les rejets par motif.
# Règle : ce fichier n'importe aucun autre fichier du projet.

import pandas as pd

# les colonnes du fichier brut
COLONNES = ["site", "latitude", "longitude", "horodatage", "temperature", "unite"]
# les colonnes qu'on garde à la fin
COLONNES_PROPRES = ["site", "latitude", "longitude", "horodatage", "temperature_c"]
# les limites de température possibles dans un entrepôt
TEMP_MIN = -20
TEMP_MAX = 60


def nettoyer_texte(df):
    # je fais une copie pour ne pas modifier le tableau d'origine
    df = df.copy()
    for col in COLONNES:
        # j'enlève les espaces au début et à la fin
        df[col] = df[col].astype("string").str.strip()
        # une case vide devient une vraie valeur manquante
        df[col] = df[col].replace("", pd.NA)
    # première lettre en majuscule pour le site
    df["site"] = df["site"].str.title()
    # l'unité en majuscule (c devient C, f devient F)
    df["unite"] = df["unite"].str.upper()
    return df


def nettoyer(df_brut):
    # cette fonction nettoie le tableau et compte les rejets
    # l'ordre : texte, champ vide, illisible, F vers C, aberrant, doublon
    rejets = {"champ_vide": 0, "illisible": 0, "aberrant": 0, "doublon": 0}
    df = nettoyer_texte(df_brut)

    # champ vide : une ligne a au moins une case vide
    masque_vide = df[COLONNES].isna().any(axis=1)
    rejets["champ_vide"] = int(masque_vide.sum())
    df = df[~masque_vide].copy()

    # illisible : on essaie de convertir, si ça rate la case devient vide
    # je remplace la virgule par un point (21,5 devient 21.5, c'est valide)
    temperature = df["temperature"].str.replace(",", ".", regex=False)
    df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
    df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")
    df["temperature_c"] = pd.to_numeric(temperature, errors="coerce")
    df["horodatage"] = pd.to_datetime(
        df["horodatage"], format="%Y-%m-%d %H:%M", errors="coerce"
    )
    # les colonnes converties qui sont restées vides sont illisibles
    nouvelles = ["latitude", "longitude", "horodatage", "temperature_c"]
    masque_illisible = df[nouvelles].isna().any(axis=1)
    rejets["illisible"] = int(masque_illisible.sum())
    df = df[~masque_illisible].copy()

    # les nombres en type float
    for col in ["latitude", "longitude", "temperature_c"]:
        df[col] = df[col].astype("float64")

    # conversion F vers C (ce sont des mesures valides, pas des erreurs)
    # je le fais avant de chercher les aberrants
    masque_f = df["unite"] == "F"
    df.loc[masque_f, "temperature_c"] = (
        (df.loc[masque_f, "temperature_c"] - 32) * 5 / 9
    ).round(1)

    # aberrant : la température est en dehors de -20 à 60
    masque_aberrant = ~df["temperature_c"].between(TEMP_MIN, TEMP_MAX)
    rejets["aberrant"] = int(masque_aberrant.sum())
    df = df[~masque_aberrant].copy()

    # doublon : même site à la même heure, même si la valeur est différente
    # je garde la première ligne et je rejette les suivantes
    masque_doublon = df.duplicated(subset=["site", "horodatage"], keep="first")
    rejets["doublon"] = int(masque_doublon.sum())
    df = df[~masque_doublon].copy()

    # je garde seulement les colonnes propres et je refais les numéros de ligne
    df = df[COLONNES_PROPRES].reset_index(drop=True)
    return df, rejets


if __name__ == "__main__":
    # petit test avec des données inventées
    test = pd.DataFrame([
        ["Entrepot Ouest", "47.2", "-1.5", "2026-03-01 11:00", "22.1", "C"],
        ["  ENTREPOT SUD  ", "43.2", "5.3", "2026-03-24 00:00", "17.7", "C"],
        ["", "", "", "", "", ""],
        ["Depot Alpes", "45.1", "5.7", "2026-03-19 08:00", "inconnu", "C"],
        ["Entrepot Nord", "50.6", "3.0", "2026-03-11 23:00", "72.7", "F"],
        ["Depot Alpes", "45.1", "5.7", "2026-03-18 08:00", "1500", "C"],
        ["Entrepot Ouest", "47.2", "-1.5", "2026-03-01 11:00", "22.1", "C"],
    ], columns=COLONNES)
    propre, rejets = nettoyer(test)
    # attendu : 1 champ_vide, 1 illisible, 1 aberrant, 1 doublon
    print(rejets)
    # attendu : 3 lignes
    print(propre)