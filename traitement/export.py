# Fichier destiné à : Yann
# Rôle : écrire rapport.csv et rapport.json.
# Règle : ce fichier n'importe aucun autre fichier du projet.

import json
import pandas as pd


def ecrire_csv(df, chemin):
    """Reçoit : un DataFrame et le chemin de sortie (rapport.csv).
    Rend : le chemin écrit. Utiliser index=False."""
    df.to_csv(chemin, index=False)
    return chemin


def ecrire_json(dictionnaire, chemin):
    """Reçoit : un dictionnaire et le chemin de sortie (rapport.json).
    Rend : le chemin écrit. Structure attendue par le prof :
    source, lignes_lues, lignes_retenues, rejets, appels_api, resultats."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(dictionnaire, fichier, indent=4, ensure_ascii=False)
    return chemin


if __name__ == "__main__":
    # Teste ta partie ici avec ton propre petit exemple

    #je crée un petit tableau de test
    df_test = pd.DataFrame({
        "site": ["Entrepot_A", "Entrepot_B"],
        "temperature_C": [22.5, 19.8],
        "temp_exterieure": [15.0, 12.5],
        "ecart": [7.5, 7.3]
    })
    #je teste l'exportattion du csv
    ecrire_csv(df_test, "test_rapport.csv")

    #je crée un dictionnaire de test
    donnees_test = {
        "source": "2_releves_sites.csv",
        "lignes_lues": 311,
        "lignes_retenues": 300,
        "rejets": {
            "champs_vide": 3,
            "illisible": 2,
            "aberrant": 4,
            "doublon": 2,
        },
        "appels_api": 8,
        "resultats": {
            "site_mieux_isole": "Entrepot_A",
            "correlation": 0.85
        }
    }

    #je teste l'exportation du JSON
    ecrire_json(donnees_test, "test_rapport.json")

