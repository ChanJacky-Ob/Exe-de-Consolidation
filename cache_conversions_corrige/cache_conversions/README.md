# Exercice 3 — Cache de conversions
Singleton + Fabrique, corrigé complet et commenté.

## Lancer
Depuis ce dossier dans PowerShell :

    py main.py

Aucune dépendance externe, Python 3.9 ou supérieur.
Linux/macOS : python3 main.py.

## Tester

    py -m unittest discover -s tests -v

## Fichiers
- cache.py : Singleton, dictionnaire des résultats, compteur bonus.
- fabrique.py : sélection du convertisseur et ValueError.
- convertisseurs.py : convertisseurs CSV/JSON fournis dans l'énoncé.
- main.py : démonstration et résultat attendu.
- NOTES_EXAMEN.md : réponses de la partie A, explications et UML.
- tests/test_cache.py : tests unitaires.

## Conventions
Le cache garde les chaînes complètes en mémoire, sans limite de taille ni expiration.
Le compteur historique des coups de cache reste disponible après vider().
Les formats sont exactement csv et json, en minuscules, comme dans l'énoncé.
Les convertisseurs supposent les données tabulaires du code de départ
(JSON : liste de dictionnaires de colonnes compatibles). Ce Singleton pédagogique
est destiné à une exécution simple dans un processus ; il ne garantit pas
l'unicité entre processus ni les accès concurrents.
