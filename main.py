# Fichier destiné à : Kenyone
# Rôle : lancer toute la chaîne dans l'ordre et faire tous les print.
# Aucun calcul ici : on appelle seulement les fonctions des autres fichiers.
# Kenyone s'occupe aussi du .gitignore (avec .venv/ et __pycache__/) et du requirements.txt.

from traitement.lecture import charger_csv, explorer
from traitement.nettoyage import nettoyer
from traitement.enrichissement import enrichir
from traitement.analyse import analyser
from traitement.export import ecrire_csv, ecrire_json


def main():
    # 1. df_brut = charger_csv("2_releves_sites.csv")
    # 2. infos = explorer(df_brut)
    # 3. df_propre, rejets = nettoyer(df_brut)
    # 4. df_meteo, nb_appels = enrichir(df_propre)
    # 5. df_final, resultats = analyser(df_meteo)
    # 6. ecrire_csv(df_final, "rapport.csv")
    # 7. ecrire_json({...}, "rapport.json")
    # 8. print : lignes lues, retenues, rejets par motif, taux de rejet, classement
    pass


if __name__ == "__main__":
    main()
