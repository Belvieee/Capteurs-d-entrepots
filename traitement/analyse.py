# Fichier destiné à : Redha

import pandas as pd
import numpy as np


def analyser(df):
    df = df.copy()
    df["ecart"] = df["temperature_c"] - df["temp_exterieure"]

    # regrouper les sites et calculer les moyennes
    ecart_moyen = df.groupby("site")["ecart"].mean()

    # pour stocker les resultat dans un dictionaire
    resultats = {
        "ecart_moyen_par_site": ecart_moyen.to_dict()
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