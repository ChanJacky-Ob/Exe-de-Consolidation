# Exercice 4 — File d'attente de jobs

Corrigé commenté : Singleton, FIFO, Worker abstrait, injection de dépendance,
bonus avec la Fabrique CSV/JSON de l'exercice 3.

## Exécution (Python 3.10+)
Dans PowerShell, depuis le dossier extrait :

    py main.py

    py demo_bonus.py

Tests :

    py -m unittest discover -s tests -v

Aucune bibliothèque externe.

## Fichiers
- job.py : code de départ conservé sans modification fonctionnelle.
- file_attente.py : Singleton, soumission et traitement FIFO.
- workers.py : interface Worker, WorkerConsole et bonus WorkerConvertisseur.
- fabrique.py / convertisseurs.py : code de l'exercice 3 autonome.
- main.py : démonstration de l'énoncé.
- demo_bonus.py : démonstration de la conversion réelle.
- NOTES_EXAMEN.md : réponses théoriques, explications, UML et pièges.
- tests/ : tests unitaires.

## Conventions et limites
FileAttente est unique par processus. Des verrous protègent la création
et la liste ; un verrou distinct sérialise les traitements. La liste contient
uniquement les jobs en attente, pas celui déjà retiré pour traitement.
Si un worker lève une exception, le job est déjà retiré (pas de nouvelle tentative
automatique). Le traitement est synchrone dans le thread qui appelle
traiter_prochain ; pour une interface non bloquante, le client doit lancer
ce traitement dans un thread de fond. Il ne s'agit pas d'une file persistante
ou distribuée. La liste et pop(0) sont conservés conformément à l'énoncé.
