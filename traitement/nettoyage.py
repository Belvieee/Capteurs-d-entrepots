# Fichier destiné à : Ornis
# Rôle : normaliser le texte, nettoyer, valider et compter les rejets par motif.
# Règle : ce fichier n'importe aucun autre fichier du projet.

import pandas as pd


def nettoyer(df_brut):
    """Reçoit : le DataFrame brut (colonnes en texte).
    Rend : (df_propre, rejets)
    - df_propre : colonnes site, latitude, longitude, horodatage (datetime), temperature_c (nombre)
    - rejets : {"champ_vide": n, "illisible": n, "aberrant": n, "doublon": n}
    Ordre des tests : texte nettoyé, champ vide, illisible, conversion F vers C,
    aberrant (hors -20 à 60 °C), doublon (site + horodatage)."""
    pass


if __name__ == "__main__":
    # Teste ta partie ici avec ton propre petit exemple
    pass
