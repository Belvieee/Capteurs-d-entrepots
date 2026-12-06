# Fichier destiné à : Redha

import pandas as pd
import numpy as np


def analyser(df):
    df = df.copy()
    df["ecart"] = df["temperature_c"] - df["temp_exterieure"]

    # regrouper les sites et calculer les moyennes
    ecart_moyen = df.groupby("site")["ecart"].mean()

    # Calcul de l'ecart-type des temperatures interieures par site
    ecart_type = df.groupby("site")["temperature_c"].apply(np.std)

    # Calcul des statistiques des temperatures interieures par site
    statistiques = df.groupby("site")["temperature_c"].agg(
        ["mean", "min", "max", "count"]
    )
    # Calcul de la correlation entre interieur et exterieur
    correlation = np.corrcoef(
        df["temperature_c"],
        df["temp_exterieure"]
    )[0, 1]
    # trier les sites par ecart-type croissant
    classement = ecart_type.sort_values()

    # réecuperer les cinq meilleurs sites
    classement_top5 = classement.head(5).index.tolist()

    # recuperer le site ayant le plus faible ecart-type et si ya pas dd site alors yaura pas d'erreur
    site_mieux_isole = classement.index[0] if not classement.empty else None
    # pour stocker les resultat dans un dictionaire
    resultats = {
        "ecart_type_par_site": ecart_type.to_dict() ,
        "ecart_moyen_par_site": ecart_moyen.to_dict(),
        "statistiques_par_site": statistiques.to_dict(orient="index"),
        "correlation": float(correlation),
        "classement_top5": classement_top5,
        "site_mieux_isole": site_mieux_isole
    }

    return df, resultats


if __name__ == "__main__": # pour verifier mes analyse
    df_test = pd.DataFrame({
        "site": ["Nord", "Nord", "Sud", "Sud"],
        "temperature_c": [22,24, 25, 21],
        "temp_exterieure": [12, 10, 17, 15]
    })

    tableau, resultats = analyser(df_test)
    print(tableau)
    print(resultats)
