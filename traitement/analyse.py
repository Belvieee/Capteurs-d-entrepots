# Fichier destiné à : Redha

import pandas as pd
import numpy as np


def analyser(df):
    # je fais une copie pour ne pas modifier le tableau d'origine
    df = df.copy()
    # l'écart = température intérieure moins température extérieure
    df["ecart"] = df["temperature_c"] - df["temp_exterieure"]

    # groupby 1 : l'écart moyen pour chaque site
    ecart_moyen = df.groupby("site")["ecart"].mean()

    # groupby 2 : l'écart-type des températures intérieures pour chaque site
    # je passe par numpy pour être sûr du calcul (ddof=0)
    ecart_type = df.groupby("site")["temperature_c"].apply(
        lambda x: np.std(x.to_numpy())
    )

    # groupby 3 : plusieurs statistiques d'un coup avec agg
    statistiques = df.groupby("site")["temperature_c"].agg(
        ["mean", "min", "max", "count"]
    )

    # je garde seulement les lignes qui ont la météo extérieure
    # (si l'API a échoué pour un site, temp_exterieure est vide)
    valides = df.dropna(subset=["temperature_c", "temp_exterieure"])

    # corrélation globale entre intérieur et extérieur (tous les sites ensemble)
    # il faut au moins 3 lignes pour que ça ait un sens
    if len(valides) > 2:
        correlation = np.corrcoef(
            valides["temperature_c"],
            valides["temp_exterieure"]
        )[0, 1]
    else:
        correlation = np.nan

    # corrélation pour chaque site
    # plus elle est proche de 0, plus le site suit peu l'extérieur
    correlation_par_site = {}
    for site, groupe in valides.groupby("site"):
        # il faut au moins 3 points pour que ça ait un sens
        if len(groupe) > 2:
            c = np.corrcoef(groupe["temperature_c"], groupe["temp_exterieure"])[0, 1]
            correlation_par_site[site] = float(c)

    # je trie les sites par écart-type croissant (le plus stable en premier)
    classement = ecart_type.sort_values()

    # je garde les cinq premiers sites
    classement_top5 = classement.head(5).index.tolist()

    # le site mieux isolé = celui qui a le plus petit écart-type
    # s'il n'y a aucun site, je mets None pour éviter une erreur
    site_mieux_isole = classement.index[0] if not classement.empty else None

    # je range tous les résultats dans un dictionnaire
    resultats = {
        "ecart_type_par_site": ecart_type.to_dict(),
        "ecart_moyen_par_site": ecart_moyen.to_dict(),
        "statistiques_par_site": statistiques.to_dict(orient="index"),
        "correlation": float(correlation),
        "correlation_par_site": correlation_par_site,
        "classement_top5": classement_top5,
        "site_mieux_isole": site_mieux_isole,
    }

    return df, resultats


if __name__ == "__main__":
    # petit test avec des données inventées
    df_test = pd.DataFrame({
        "site": ["Nord", "Nord", "Sud", "Sud"],
        "temperature_c": [22, 24, 25, 21],
        "temp_exterieure": [12, 10, 17, 15],
    })

    tableau, resultats = analyser(df_test)
    print(tableau)
    print(resultats)