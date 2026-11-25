# CONTRAT DU GROUPE (Sujet 2, Capteurs d'entrepôt)

Ce fichier dit pour chaque fichier de code : le nom de la fonction, ce qu'elle reçoit et ce qu'elle rend.
Chacun écrit sa fonction en respectant ces noms. Comme ça tout s'emboîte à la fin.

Règle 1 : on n'importe jamais le fichier d'un autre. On utilise seulement pandas, numpy, requests, json.
Règle 2 : chacun teste son fichier avec ses propres petites données dans `if __name__ == "__main__":`.
Règle 3 : aucune fonction ne fait de `print`. Elle rend son résultat. L'affichage se fait uniquement dans main.py.

## Les noms de colonnes (à respecter exactement)

| Étape | Colonnes |
|---|---|
| Brut (tout en texte) | site, latitude, longitude, horodatage, temperature, unite |
| Propre (après nettoyage) | site, latitude, longitude, horodatage, temperature_c |
| Après l'API | colonnes précédentes + temp_exterieure |
| Après l'analyse | colonnes précédentes + ecart |

`ecart` = temperature_c moins temp_exterieure.

Le dictionnaire des rejets a toujours ces clés :
`{"champ_vide": 0, "illisible": 0, "aberrant": 0, "doublon": 0}`

---

## Brian : traitement/lecture.py

```python
import pandas as pd

def charger_csv(chemin):
    """Reçoit : le chemin du fichier CSV (texte).
    Rend : un DataFrame brut, toutes les colonnes lues en texte (dtype=str)."""

def explorer(df_brut):
    """Reçoit : le DataFrame brut.
    Rend : un dictionnaire avec les clés
    "forme" (lignes, colonnes), "colonnes" (liste), "types" (dict colonne -> type),
    "manquants" (dict colonne -> nombre de valeurs vides)."""
```

## Ornis : traitement/nettoyage.py

```python
import pandas as pd

def nettoyer(df_brut):
    """Reçoit : le DataFrame brut (colonnes en texte).
    Rend : (df_propre, rejets)
    - df_propre : colonnes site, latitude, longitude, horodatage (datetime), temperature_c (nombre)
    - rejets : dictionnaire {"champ_vide": n, "illisible": n, "aberrant": n, "doublon": n}
    Ordre des tests : texte nettoyé, champ vide, illisible, conversion F vers C,
    aberrant (hors -20 à 60), doublon (site + horodatage)."""
```

## Maimouna : traitement/enrichissement.py

```python
import pandas as pd
import requests

def appeler_meteo(latitude, longitude, date_debut, date_fin):
    """Reçoit : coordonnées et dates (texte AAAA-MM-JJ).
    Rend : un dictionnaire {date: temperature_moyenne} ou None si l'appel échoue
    ou si l'API ne renvoie rien. Vérifier status_code == 200, timeout=5."""

def enrichir(df_propre):
    """Reçoit : le DataFrame propre.
    Rend : (df, nb_appels)
    - df : le même tableau avec la colonne temp_exterieure en plus
    - nb_appels : nombre d'appels API faits (un seul par site distinct)"""
```

## Redha : traitement/analyse.py

```python
import pandas as pd
import numpy as np

def analyser(df):
    """Reçoit : le DataFrame avec temp_exterieure.
    Rend : (df_avec_ecart, resultats)
    - df_avec_ecart : le même tableau avec la colonne ecart en plus
    - resultats : dictionnaire avec les clés
      "ecart_moyen_par_site", "ecart_type_par_site", "correlation",
      "classement_top5" (liste triée, 5 maximum), "site_mieux_isole"."""
```

## Yann : traitement/export.py

```python
import pandas as pd

def ecrire_csv(df, chemin):
    """Reçoit : un DataFrame et le chemin de sortie (rapport.csv).
    Rend : le chemin écrit. Utiliser index=False."""

def ecrire_json(dictionnaire, chemin):
    """Reçoit : un dictionnaire et le chemin de sortie (rapport.json).
    Rend : le chemin écrit. Structure du dictionnaire attendue par le prof :
    source, lignes_lues, lignes_retenues, rejets, appels_api, resultats."""
```

## Kenyone : main.py

main.py n'a aucune logique de calcul. Il appelle dans cet ordre et fait les `print` :

```python
df_brut = charger_csv("2_releves_sites.csv")
infos = explorer(df_brut)
df_propre, rejets = nettoyer(df_brut)
df_meteo, nb_appels = enrichir(df_propre)
df_final, resultats = analyser(df_meteo)
ecrire_csv(df_final, "rapport.csv")
ecrire_json({...}, "rapport.json")
# puis les print : lignes lues, retenues, rejets par motif, taux de rejet, classement
```

Kenyone fait aussi le `.gitignore` (avec .venv/ et __pycache__/) et le `requirements.txt` (pip freeze).
