# Capteurs d'entrepôt : températures internes et météo extérieure

Projet de programmation Python (GENNEXE, M. Taalbi Rabah), sujet 2.

## Ce que fait le programme

Le fichier `2_releves_sites.csv` contient des relevés de température pris dans 8 entrepôts. Il est volontairement sale : lignes vides, doublons, valeurs illisibles ou aberrantes, espaces et casse incohérents, et deux unités mélangées (Celsius et Fahrenheit).

Notre programme :

1. lit le fichier et l'explore (forme, colonnes, types, valeurs manquantes) ;
2. nettoie les données et compte les rejets par motif ;
3. récupère la température extérieure de chaque site avec l'API Open-Meteo (archive météo) ;
4. calcule l'écart entre la température intérieure et la température extérieure ;
5. produit trois sorties : l'affichage console, `rapport.csv` et `rapport.json`.

Le but est de répondre à une question : **quel site est le mieux isolé ?**

## Organisation du code

```
projet/
├── main.py                  point d'entrée : il appelle les modules dans l'ordre et affiche les résultats
├── 2_releves_sites.csv      le fichier fourni
├── requirements.txt
├── README.md
├── .gitignore
└── traitement/
    ├── __init__.py
    ├── lecture.py           charger le CSV et l'explorer
    ├── nettoyage.py         normaliser, nettoyer, valider, compter les rejets
    ├── enrichissement.py    appels à l'API Open-Meteo
    ├── analyse.py           calculs pandas et NumPy, classement
    └── export.py            écriture de rapport.csv et rapport.json
```

Petit écart avec la structure proposée dans les consignes : nous avons séparé le nettoyage de la lecture, dans un fichier nettoyage.py. Nous sommes six dans le groupe et nous voulions que chacun ait son propre fichier de code. Chaque fonction a un rôle précis et renvoie son résultat au lieu de l'afficher, et les print se trouvent uniquement dans main.py. Dans nettoyage.py, la fonction nettoyer() a un seul rôle : nettoyer les données. Ses étapes (retrait des espaces, champs vides, valeurs illisibles, conversion Fahrenheit vers Celsius, valeurs aberrantes, doublons) sont les parties de ce nettoyage. Elles sont écrites à la suite dans l'ordre décidé plus haut, car cet ordre détermine les compteurs de rejets et doit rester lisible d'un seul coup d'œil.

## Installation

Il faut Python 3 et une connexion internet (pour l'API).

```
git clone https://github.com/Belvieee/Capteurs-d-entrepots.git
cd Capteurs-d-entrepots
python -m venv .venv
```

Activer l'environnement :

- Windows : `.venv\Scripts\activate`
- Mac ou Linux : `source .venv/bin/activate`

Puis installer les bibliothèques :

```
pip install -r requirements.txt
```

## Lancement

```
python main.py
```

Le programme n'a besoin d'aucune modification préalable. Il affiche le bilan dans la console et crée `rapport.csv` et `rapport.json` à la racine du projet.

## Nos choix de nettoyage

**Ordre des tests.** L'ordre change les compteurs, donc nous l'avons décidé avant d'écrire le code :

1. normalisation du texte (espaces retirés, casse homogène) ;
2. champ obligatoire vide (`champ_vide`) ;
3. valeur illisible, par exemple du texte à la place d'un nombre (`illisible`) ;
4. conversion des Fahrenheit en Celsius ;
5. valeur aberrante, hors de l'intervalle −20 à 60 °C (`aberrant`) ;
6. doublon (`doublon`).

**Conversion avant la plausibilité.** Un relevé en Fahrenheit est une mesure valide. Une fois converti il tombe dans la plage normale, alors que non converti il paraîtrait aberrant et serait écarté à tort. Nous convertissons donc avant de tester l'intervalle.

**Doublons.** Une ligne est identifiée par le couple `site` + `horodatage`. Deux relevés du même site au même moment sont un doublon, même si les valeurs diffèrent. Nous retirons les espaces avant de chercher les doublons, sinon `"Entrepot Ouest "` et `"Entrepot Ouest"` seraient vus comme deux sites différents.

## Appels à l'API

L'API utilisée est `https://archive-api.open-meteo.com/v1/archive`, avec `temperature_2m_mean` en valeurs journalières.

- Nous faisons **un seul appel par site distinct** (8 sites, donc 8 appels et non un par ligne). Les réponses sont rangées dans un dictionnaire.
- La période demandée à l'API est celle couverte par les relevés du fichier.
- La fonction d'appel renvoie un résultat ou `None`. Elle vérifie que `status_code == 200` avant d'utiliser `.json()`, utilise `timeout=5` et gère le cas où l'API répond sans donnée.
- Chaque relevé est ensuite apparié à la température extérieure de son jour.

## Résultats

**Bilan du nettoyage**

| Indicateur | Valeur |
|---|---|
| Lignes lues | 311 |
| Lignes retenues | 285 |
| Rejets : champ vide | 6 |
| Rejets : illisible | 7 |
| Rejets : aberrant | 3 |
| Rejets : doublon | 10 |
| Taux de rejet | 8,4 % |
| Appels API | 8 |

**Écart intérieur / extérieur par site**

| Site | Écart moyen (°C) | Écart-type (°C) |
|---|---|---|
| Depot Alpes | 10,53 | 3,50 |
| Depot Atlantique | 9,45 | 3,40 |
| Entrepot Est | 12,71 | 3,36 |
| Entrepot Nord | 10,88 | 3,90 |
| Entrepot Ouest | 10,32 | 2,97 |
| Entrepot Sud | 9,19 | 3,09 |
| Plateforme Centre | 11,71 | 2,84 |
| Plateforme Rhone | 12,10 | 3,03 |

Corrélation entre températures intérieures et extérieures (`np.corrcoef`) : 0,09 sur l'ensemble des relevés. Elle est très faible : la température intérieure suit peu celle de l'extérieur, tous sites confondus.

**Site le mieux isolé : Plateforme Centre**

Justification : Plateforme Centre a le plus petit écart-type de température intérieure, 2,84 °C, contre 3,90 °C pour Entrepot Nord, le moins stable. Sa température intérieure varie donc le moins, ce qui est ce que l'on attend d'un site bien isolé. Ce choix repose sur l'écart-type seul : la corrélation par site est faible partout (de −0,09 à 0,36), mais Plateforme Centre a la plus élevée des huit (0,36), donc un autre critère pourrait désigner un autre site.

## Répartition du travail

| Membre | Fichier |
|---|---|
| Brian | `traitement/lecture.py` |
| Ornis | `traitement/nettoyage.py` et `README.md` |
| Maimouna | `traitement/enrichissement.py` |
| Redha | `traitement/analyse.py` |
| Yann | `traitement/export.py` |
| Kenyone | `main.py`, `.gitignore` et `requirements.txt` |

Chacun a travaillé dans sa propre branche, avec des commits réguliers. Le travail a ensuite été fusionné dans main avec git merge.