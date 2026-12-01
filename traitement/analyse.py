# Fichier destiné à : Redha

import pandas as pd
import numpy as np


def analyser(df):
    df = df.copy()
    df["ecart"] = df["temperature_c"] - df["temp_exterieure"]

    return df, {}


if __name__ == "__main__":
    df_test = pd.DataFrame({
        "site": ["Nord", "Sud", "Ouest"],
        "temperature_c": [22, 25, 20],
        "temp_exterieure": [12, 17, 15]
    })

    tableau, resultats = analyser(df_test)
    print(tableau)