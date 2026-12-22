# Fiche de révision — Exercice 4

## Partie A — réponses

1. Singleton : tous les modules du même processus partagent la même instance
   et la même liste. Sinon, un worker pourrait ne pas voir les jobs soumis ailleurs.
2. Injection de dépendance : recevoir le worker permet de choisir l'algorithme
   depuis le client et de fournir un faux worker pour tester sans conversion réelle.
3. Stratégie : Worker est l'abstraction ; WorkerConsole et WorkerConvertisseur
   sont des stratégies de traitement interchangeables, sélectionnées par le client.
   FileAttente dépend de l'abstraction Worker (DIP), peut accepter une nouvelle
   stratégie sans changer sa boucle (OCP), et les stratégies compatibles respectent
   le contrat (LSP). La hiérarchie seule représente aussi l'héritage/polymorphisme.
4. FileAttente contient des Job (association de référence, pas nécessairement
   composition stricte), utilise un Worker passé en paramètre (dépendance).
   WorkerConsole et WorkerConvertisseur héritent de Worker. Worker utilise Job.

## UML
```mermaid
classDiagram
    FileAttente --> "0..*" Job : contient
    FileAttente ..> Worker : utilise
    Worker ..> Job : traite
    Worker <|-- WorkerConsole
    Worker <|-- WorkerConvertisseur
    WorkerConvertisseur ..> Fabrique : utilise
    class Job {
        <<dataclass>>
        +id : int
        +format_entree : str
        +format_sortie : str
        +contenu : str
        +soumis_le : datetime
        +__post_init__()
    }
    class FileAttente {
        <<Singleton>>
        #_instance : FileAttente
        #_verrou_classe : Lock
        #_jobs : list
        #_verrou_jobs : Lock
        #_verrou_traitement : Lock
        +__new__(cls) FileAttente
        #_initialiser()
        +soumettre(job)
        +traiter_prochain(worker) str
        +nb_en_attente() int
    }
    class Worker {
        <<abstract>>
        +traiter(job) str
    }
    class WorkerConsole {
        +traiter(job) str
    }
    class WorkerConvertisseur {
        +traiter(job) str
    }
    class Fabrique {
        <<module>>
        +get_convertisseur(entree, sortie)
    }
```

Note : traiter_prochain() peut aussi retourner None ; la fabrique est un module
et non une classe Python. Les verrous sont indiqués dans le diagramme.

## Ordre FIFO (First In, First Out)

```text
soumettre(1), soumettre(2), soumettre(3)
liste : [1, 2, 3]
pop(0) -> 1 ; reste [2, 3]
pop(0) -> 2 ; reste [3]
pop(0) -> 3 ; reste []
file vide -> None
```

## À mémoriser
| Code | Signification |
|---|---|
| @dataclass | Génère notamment __init__, __repr__, __eq__ |
| __post_init__() | Appel après le __init__ généré |
| datetime.now() | Date et heure courantes |
| _instance = None | Attribut de classe |
| threading.Lock() | Verrou d'exclusion mutuelle |
| with cls._verrou_classe | Protéger la création, libération automatique |
| super().__new__(cls) | Créer une instance |
| instance._initialiser() | Initialiser les données une seule fois |
| return cls._instance | Retourner la même instance |
| self._jobs.append(job) | Ajouter à la fin |
| self._jobs.pop(0) | Retirer et retourner le premier (FIFO) |
| self._jobs.pop() | Retirer le dernier (LIFO), incorrect ici |
| if not self._jobs | Vérifier si la liste est vide |
| return None | Aucun job à traiter |
| worker.traiter(job) | Délégation et polymorphisme |
| len(self._jobs) | Nombre de jobs en attente |
| @abstractmethod | Oblige la classe concrète à implémenter traiter |
| get_convertisseur(...) | Créer le convertisseur approprié |

## SOLID
- SRP : Job contient les données, FileAttente conserve la file et orchestre,
  Worker traite, Fabrique crée.
- DIP : FileAttente manipule Worker plutôt que WorkerConsole.
- OCP : ajouter WorkerConvertisseur sans modifier FileAttente.
- LSP : tout worker respectant le contrat traiter(Job) -> str est utilisable.

## Pièges d'examen
- Initialiser la liste dans __init__ sans protection : effacer les jobs à chaque appel.
- Oublier le verrou de classe : risque de double création concurrente.
- Tester si la file est vide après pop : IndexError.
- Utiliser pop() : ordre inversé (LIFO).
- Créer WorkerConsole() dans traiter_prochain : dépendance concrète et tests difficiles.
- Oublier return worker.traiter(job) : résultat perdu.
- WorkerConsole : doit afficher ET retourner le message.
- WorkerConvertisseur : retourne seulement le contenu converti.
- Le verrou de classe protège la création, pas toutes les opérations sur la liste.
- Ne pas confondre soumission et exécution asynchrone : la méthode traite
  synchroniquement ; un thread de fond est nécessaire pour ne pas bloquer l'UI.

## Mini-exercice
Écrire un Worker qui retourne seulement l'identifiant du job :

```python
class WorkerTest(Worker):
    def traiter(self, job: Job) -> str:
        return str(job.id)
```

Il n'est pas nécessaire de modifier FileAttente.
