# TransFormateur — Exercices 1 et 2

Corrigé des énoncés fournis dans la conversation. L'archive ex1.zip jointe
portait sur d'autres exercices (Stratégie : réductions et tris), elle n'a pas
été modifiée.

## Exercice 1 : Journal (Singleton)

    cd exercice1
    py main.py
    py -m pip install -r requirements.txt
    py -m pytest -q

La démonstration main.py est conservée telle que fournie.
Le bonus vider() et les deux tests pytest demandés sont inclus, ainsi
qu'un test supplémentaire de vider(). Singleton pédagogique dans un processus,
sans garantie d'accès concurrent.

## Exercice 2 : Notifications (Fabrique)

Depuis le dossier exercice2 :

    py main.py
    py -m unittest -v

Aucun courriel ni SMS réel n'est envoyé.
L'énoncé contient une incohérence : main.py passe Alice et 555-1234 mais
l'exemple de résultat affiche alice@example.com et +1-000-0000. Le corrigé
respecte les destinataires réellement transmis, sans valeurs codées en dur.
Les trois canaux sont strictement en minuscules comme dans l'énoncé.

## Révision
NOTES_EXAMEN.md contient les réponses aux parties A, les deux UML et une
fiche de mémorisation.
