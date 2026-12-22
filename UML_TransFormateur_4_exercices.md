# TransFormateur — UML et aide-mémoire 420-3D3

Quatre exercices : cache de conversions, file d'attente de jobs, journal d'événements et notifications. Les éléments bonus sont inclus. Les diagrammes sont basés sur les énoncés des exercices et représentent une solution pédagogique.

## 1. Cache de conversions — Singleton + Fabrique

```mermaid
classDiagram
    class Cache {
        <<Singleton>>
        -Cache _instance$
        -dict _resultats
        -int _coups
        +__new__(cls)
        -_initialiser()
        +convertir(format_entree, format_sortie, contenu) str
        +taille() int
        +vider() None
        +statistiques() int
    }
    class Fabrique {
        <<module>>
        +get_convertisseur(format_entree, format_sortie)
    }
    class ConvertisseurCSVversJSON {
        +convertir(contenu) str
    }
    class ConvertisseurJSONversCSV {
        +convertir(contenu) str
    }
    Cache ..> Fabrique : utilise
    Fabrique ..> ConvertisseurCSVversJSON : cree
    Fabrique ..> ConvertisseurJSONversCSV : cree
```

| Élément | Rôle |
|---|---|
| Cache | Singleton mémorisant les conversions |
| Fabrique | Module sélectionnant le convertisseur |
| ConvertisseurCSVversJSON | Conversion CSV vers JSON |
| ConvertisseurJSONversCSV | Conversion JSON vers CSV |

### Fonctionnement du cache

```mermaid
flowchart TD
    A["cache.convertir(...)"] --> B["Construire la clé"]
    B --> C{"Clé dans le cache ?"}
    C -->|Oui| D["Incrémenter le compteur"]
    D --> E["Retourner le résultat mémorisé"]
    C -->|Non| F["get_convertisseur(...)"]
    F --> G["convertisseur.convertir(contenu)"]
    G --> H["Enregistrer le résultat"]
    H --> I["Retourner le résultat"]
```

### Code à mémoriser

```python
def convertir(self, format_entree, format_sortie, contenu):
    cle = (format_entree, format_sortie, contenu)
    if cle in self._resultats:
        self._coups += 1
        return self._resultats[cle]

    convertisseur = get_convertisseur(format_entree, format_sortie)
    resultat = convertisseur.convertir(contenu)
    self._resultats[cle] = resultat
    return resultat
```

Dans `_initialiser()`, créer le dictionnaire `self._resultats = {}` et le compteur `self._coups = 0`. L'initialisation ne doit se produire qu'une fois.

**SOLID : SRP** — le cache mémorise les résultats, la fabrique crée les convertisseurs et les convertisseurs effectuent les conversions.

---

## 2. File d'attente de jobs — Singleton + Stratégie

```mermaid
classDiagram
    class FileAttente {
        <<Singleton>>
        -FileAttente _instance$
        -Lock _verrou_classe$
        -list~Job~ _jobs
        +__new__(cls)
        -_initialiser()
        +soumettre(job) None
        +traiter_prochain(worker) str
        +nb_en_attente() int
    }
    class Job {
        <<dataclass>>
        +int id
        +str format_entree
        +str format_sortie
        +str contenu
        +datetime soumis_le
        +__post_init__()
    }
    class Worker {
        <<abstract>>
        +traiter(job)* str
    }
    class WorkerConsole {
        +traiter(job) str
    }
    class WorkerConvertisseur {
        +traiter(job) str
    }
    class Fabrique {
        <<module>>
        +get_convertisseur(format_entree, format_sortie)
    }
    FileAttente "0..1" o-- "0..*" Job : contient
    FileAttente ..> Worker : utilise
    Worker <|-- WorkerConsole
    Worker <|-- WorkerConvertisseur
    Worker ..> Job : traite
    WorkerConvertisseur ..> Fabrique : utilise
```

La signature Python de `traiter_prochain()` retourne `str | None` : None si la file est vide.

| Classe | Rôle |
|---|---|
| FileAttente | Singleton centralisant les jobs |
| Job | Objet de données représentant une demande |
| Worker | Classe abstraite définissant le traitement |
| WorkerConsole | Simule le traitement |
| WorkerConvertisseur | Effectue réellement la conversion (bonus) |

### Relations à expliquer à l'examen

- FileAttente contient zéro ou plusieurs jobs : agrégation.
- FileAttente utilise Worker : dépendance.
- WorkerConsole et WorkerConvertisseur héritent de Worker : héritage.
- WorkerConvertisseur utilise la fabrique : dépendance.

### Code à mémoriser

```python
def traiter_prochain(self, worker: Worker) -> str | None:
    if not self._jobs:
        return None
    job = self._jobs.pop(0)
    return worker.traiter(job)
```

`pop(0)` retire le premier élément : **FIFO (First In, First Out).**

### Singleton avec verrou

```python
import threading

class FileAttente:
    _instance = None
    _verrou_classe = threading.Lock()

    def __new__(cls):
        with cls._verrou_classe:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialiser()
        return cls._instance

    def _initialiser(self):
        self._jobs = []
```

Le verrou protège la création de l'instance unique contre les accès simultanés. Les opérations sur la file nécessitent une protection supplémentaire si plusieurs threads y accèdent simultanément. La file ne crée pas automatiquement un thread de traitement.

**SOLID :**

- DIP : la file dépend de l'abstraction Worker.
- OCP : on peut ajouter un nouveau worker sans modifier la file.
- LSP : les workers concrets respectent le contrat de Worker.

---

## 3. Journal d'événements — Singleton

```mermaid
classDiagram
    class Journal {
        <<Singleton>>
        -Journal _instance$
        -list~str~ _messages
        +__new__(cls)
        -_initialiser()
        +enregistrer(message) None
        +afficher() None
        +nb_messages() int
        +vider() None
    }
    class ModuleConversion {
        <<module>>
        +convertir_fichier(nom) None
    }
    class ModuleValidation {
        <<module>>
        +valider_fichier(nom) bool
    }
    ModuleConversion ..> Journal : utilise
    ModuleValidation ..> Journal : utilise
```

Les fonctions de conversion et de validation (dans main.py dans l'énoncé) sont représentées comme des modules logiques. Elles utilisent la même instance de Journal.

### Code à mémoriser

```python
class Journal:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialiser()
        return cls._instance

    def _initialiser(self):
        self._messages = []

    def enregistrer(self, message):
        self._messages.append(message)

    def afficher(self):
        for msg in self._messages:
            print(msg)

    def nb_messages(self):
        return len(self._messages)

    def vider(self):
        self._messages.clear()
```

### Vérification de l'identité des objets

```python
a = Journal()
b = Journal()

a.vider()
a.enregistrer("Conversion réussie")

print(a is b)           # True
print(b.nb_messages())  # 1
```

**Attention :** en UML, souligner l'attribut de classe `_instance`. Le symbole `$` de Mermaid sert à marquer un membre statique dans le diagramme.

Ne pas réinitialiser la liste dans `__init__`, car cette méthode peut être appelée à chaque appel de Journal().

---

## 4. Envoi de notifications — Fabrique

```mermaid
classDiagram
    class Notification {
        <<abstract>>
        +envoyer(destinataire, message)* None
    }
    class NotificationCourriel {
        +envoyer(destinataire, message) None
    }
    class NotificationSMS {
        +envoyer(destinataire, message) None
    }
    class NotificationConsole {
        +envoyer(destinataire, message) None
    }
    class FabriqueNotification {
        <<module>>
        +creer_notification(canal) Notification
    }
    Notification <|-- NotificationCourriel
    Notification <|-- NotificationSMS
    Notification <|-- NotificationConsole
    FabriqueNotification ..> NotificationCourriel : cree
    FabriqueNotification ..> NotificationSMS : cree
    FabriqueNotification ..> NotificationConsole : cree
```

| Élément | Rôle |
|---|---|
| Notification | Classe abstraite commune |
| NotificationCourriel | Produit concret |
| NotificationSMS | Produit concret |
| NotificationConsole | Produit concret |
| creer_notification() | Fonction fabrique |

### Code à mémoriser

```python
from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def envoyer(self, destinataire: str, message: str) -> None:
        pass
```

```python
def creer_notification(canal: str) -> Notification:
    if canal == "courriel":
        return NotificationCourriel()
    if canal == "sms":
        return NotificationSMS()
    if canal == "console":
        return NotificationConsole()
    raise ValueError(
        f'Canal inconnu : "{canal}". '
        'Canaux disponibles : console, courriel, sms.'
    )
```

FabriqueNotification représente un module qui expose la fonction fabrique. Une classe supplémentaire n'est pas nécessaire.

**SOLID :** SRP (responsabilité de création séparée), LSP (contrat commun des notifications), DIP lorsque le client utilise l'abstraction Notification.

---

## 5. UML global — TransFormateur

Proposition d'architecture intégrant les quatre exercices dans une même application.

```mermaid
classDiagram
    direction TB
    class Application
    class Cache {
        <<Singleton>>
    }
    class FileAttente {
        <<Singleton>>
    }
    class Journal {
        <<Singleton>>
    }
    class Job {
        <<dataclass>>
    }
    class Worker {
        <<abstract>>
    }
    class WorkerConsole
    class WorkerConvertisseur
    class FabriqueConvertisseur {
        <<module>>
    }
    class ConvertisseurCSVversJSON
    class ConvertisseurJSONversCSV
    class FabriqueNotification {
        <<module>>
    }
    class Notification {
        <<abstract>>
    }
    class NotificationCourriel
    class NotificationSMS
    class NotificationConsole

    Application ..> FileAttente
    Application ..> Journal
    Application ..> FabriqueNotification
    Application ..> WorkerConvertisseur

    FileAttente "0..1" o-- "0..*" Job
    FileAttente ..> Worker
    Worker <|-- WorkerConsole
    Worker <|-- WorkerConvertisseur
    WorkerConvertisseur ..> Cache
    Cache ..> FabriqueConvertisseur
    FabriqueConvertisseur ..> ConvertisseurCSVversJSON
    FabriqueConvertisseur ..> ConvertisseurJSONversCSV

    Notification <|-- NotificationCourriel
    Notification <|-- NotificationSMS
    Notification <|-- NotificationConsole
    FabriqueNotification ..> NotificationCourriel
    FabriqueNotification ..> NotificationSMS
    FabriqueNotification ..> NotificationConsole
```

Dans cette architecture proposée, WorkerConvertisseur passe par Cache plutôt que d'appeler directement la fabrique. Ainsi, les conversions identiques peuvent être réutilisées.

---

## 6. Résumé à mémoriser pour l'examen

| Exercice | Patron | Catégorie |
|---|---|---|
| Cache | Singleton + Fabrique | Créateur |
| File d'attente | Singleton + Stratégie | Créateur + Comportemental |
| Journal | Singleton | Créateur |
| Notifications | Fabrique | Créateur |

| Symbole UML | Signification |
|---|---|
| Triangle blanc | Héritage, pointe vers le parent |
| Losange blanc | Agrégation, côté tout |
| Losange noir | Composition, côté tout |
| Flèche pointillée | Dépendance |
| + | Public |
| - | Privé |
| # | Protégé |
| Attribut souligné | Statique |
| 0..* | Zéro ou plusieurs |
| 0..1 | Zéro ou un |
| 1 | Exactement un |
| 1..* | Au moins un |

Ouvrir le fichier dans VS Code et utiliser Ctrl + Shift + V. La prise en charge de Mermaid est nécessaire pour afficher les diagrammes graphiques. Les exemples de code sont des extraits de révision et ne constituent pas une application complète.
