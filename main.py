# Fichier destiné à : Kenyone
# Rôle : lancer toute la chaîne dans l'ordre et faire tous les print.
# Aucun calcul ici : on appelle seulement les fonctions des autres fichiers.
# Kenyone s'occupe aussi du .gitignore (avec .venv/ et __pycache__/) et du requirements.txt.

from traitement.lecture import charger_csv, explorer
from traitement.nettoyage import nettoyer
from traitement.enrichissement import enrichir
from traitement.analyse import analyser
from traitement.export import ecrire_csv, ecrire_json

# le fichier fourni et les deux fichiers qu'on crée
FICHIER = "2_releves_sites.csv"
SORTIE_CSV = "rapport.csv"
SORTIE_JSON = "rapport.json"


def main():
    # étape 1 : lire et explorer le fichier
    df_brut = charger_csv(FICHIER)
    infos = explorer(df_brut)

    # étape 2 : nettoyer
    df_propre, rejets = nettoyer(df_brut)

    # étape 3 : ajouter la météo extérieure avec l'API
    df_meteo, nb_appels = enrichir(df_propre)

    # étape 4 : analyser
    df_final, resultats = analyser(df_meteo)

    # étape 5 : écrire les deux fichiers
    ecrire_csv(df_final, SORTIE_CSV)
    lignes_lues = len(df_brut)
    lignes_retenues = len(df_propre)
    ecrire_json({
        "source": FICHIER,
        "lignes_lues": lignes_lues,
        "lignes_retenues": lignes_retenues,
        "rejets": rejets,
        "appels_api": nb_appels,
        "resultats": resultats,
    }, SORTIE_JSON)

    # taux de rejet en pourcentage (je protège contre la division par 0)
    if lignes_lues > 0:
        taux = (lignes_lues - lignes_retenues) / lignes_lues * 100
    else:
        taux = 0

    # tous les print sont ici et nulle part ailleurs
    print("===== EXPLORATION =====")
    print("Forme (lignes, colonnes) :", infos["forme"])
    print("Colonnes :", infos["colonnes"])
    print("Types :", infos["types"])
    print("Valeurs manquantes :", infos["manquants"])
    # cette clé existe seulement si Brian l'a ajoutée
    if "non_numeriques" in infos:
        print("Valeurs non numériques :", infos["non_numeriques"])

    print()
    print("===== NETTOYAGE =====")
    print("Lignes lues :", lignes_lues)
    print("Lignes retenues :", lignes_retenues)
    print("Rejets par motif :")
    for motif, nombre in rejets.items():
        print("  -", motif, ":", nombre)
    print("Taux de rejet :", round(taux, 1), "%")

    print()
    print("===== API =====")
    print("Appels API :", nb_appels)

    print()
    print("===== ANALYSE =====")
    print("Écart moyen par site :", resultats["ecart_moyen_par_site"])
    print("Écart-type par site :", resultats["ecart_type_par_site"])
    print("Corrélation :", resultats["correlation"])
    # corrélation de chaque site (plus elle est proche de 0, plus le site est isolé)
    print("Corrélation par site :", resultats["correlation_par_site"])
    print("Classement (top 5) :")
    for rang, ligne in enumerate(resultats["classement_top5"], start=1):
        print(" ", rang, ":", ligne)
    print("Site le mieux isolé :", resultats["site_mieux_isole"])

    print()
    print("Fichiers écrits :", SORTIE_CSV, "et", SORTIE_JSON)


if __name__ == "__main__":
    main()