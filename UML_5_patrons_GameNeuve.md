# UML — Les 5 patrons de conception (420-3D3)

Exemple pédagogique : extension du catalogue GameNeuve. Le TP2 actuel utilise Composite et Stratégie ; les autres patrons sont proposés ici pour la révision.

## 1. Diagramme UML complet

```mermaid
classDiagram
    direction TB

    class Composant {
        <<abstract>>
        +int id
        +str nom
        +float prix
        +prix_total()* float
        +nb_items()* int
    }

    class ProduitNumerique {
        +prix_total() float
        +nb_items() int
    }

    class Bundle {
        -list~Composant~ _enfants
        +float rabais
        +ajouter(composant)
        +retirer(composant)
        +prix_total() float
        +nb_items() int
    }

    class Fabrique {
        <<module>>
        +creer_composant(type_c, donnees) Composant
    }

    class Journal {
        <<Singleton>>
        -Journal _instance$
        -list _messages
        +__new__(cls)
        -_initialiser()
        +enregistrer(message)
        +afficher()
        +vider()
    }

    class Catalogue {
        -dict _produits
        -StrategieTri _strategie
        -list~Observateur~ _observateurs
        +creer_et_ajouter(type_c, donnees)
        +ajouter(composant)
        +changer_strategie(strategie)
        +trier() list
        +attacher(observateur)
        +detacher(observateur)
        +notifier()
    }

    class StrategieTri {
        <<abstract>>
        +trier(produits)* list
    }

    class TrierNom {
        +trier(produits) list
    }

    class TrierPrix {
        +trier(produits) list
    }

    class Sujet {
        <<abstract>>
        +attacher(observateur)*
        +detacher(observateur)*
        +notifier()*
    }

    class Observateur {
        <<abstract>>
        +actualiser(sujet)*
    }

    class NotificationConsole {
        +actualiser(sujet)
    }

    class NotificationJournal {
        +actualiser(sujet)
    }

    Composant <|-- ProduitNumerique
    Composant <|-- Bundle
    Bundle "0..*" o-- "0..*" Composant : contient

    Fabrique ..> ProduitNumerique : cree
    Fabrique ..> Bundle : cree
    Catalogue ..> Fabrique : utilise
    Catalogue "0..*" o-- "0..*" Composant : contient

    StrategieTri <|-- TrierNom
    StrategieTri <|-- TrierPrix
    Catalogue "0..*" --> "1" StrategieTri : utilise

    Sujet <|-- Catalogue
    Observateur <|-- NotificationConsole
    Observateur <|-- NotificationJournal
    Catalogue "0..*" --> "0..*" Observateur : notifie

    NotificationJournal ..> Journal : utilise
```

## 2. Composite — Structurel

```mermaid
classDiagram
    Composant <|-- ProduitNumerique
    Composant <|-- Bundle
    Bundle "0..*" o-- "0..*" Composant : enfants
```

| Classe | Rôle |
|---|---|
| `Composant` | Contrat abstrait commun |
| `ProduitNumerique` | Feuille : aucun enfant |
| `Bundle` | Composite contenant des composants |

Extrait de Bundle :

```python
# Dans __init__ :
self._enfants: list[Composant] = []

def prix_total(self):
    sous_total = sum(e.prix_total() for e in self._enfants)
    return round(sous_total * (1 - self.rabais), 2)

def nb_items(self):
    return sum(e.nb_items() for e in self._enfants)
```

**À mémoriser :** la liste doit accepter le type abstrait Composant, pour permettre les feuilles et les composites. Le calcul délègue récursivement à chaque enfant.

**SOLID :** LSP et OCP.

## 3. Fabrique — Créateur

```mermaid
classDiagram
    Fabrique ..> ProduitNumerique : cree
    Fabrique ..> Bundle : cree
    Composant <|-- ProduitNumerique
    Composant <|-- Bundle
```

```python
def creer_composant(type_c, **kwargs):
    if type_c == "produit":
        return ProduitNumerique(**kwargs)
    if type_c == "bundle":
        return Bundle(**kwargs)
    raise ValueError("Type inconnu")
```

**À mémoriser :** une fonction fabrique suffit. Elle retourne un objet concret conforme au contrat commun, ou signale un type non supporté. Dans ce diagramme, Fabrique représente un module Python et non une classe à instancier.

**SOLID :** SRP, séparation de la création et de l'utilisation. Une fabrique conditionnelle doit néanmoins être modifiée pour ajouter un type.

## 4. Singleton — Créateur

```mermaid
classDiagram
    class Journal {
        <<Singleton>>
        -Journal _instance$
        -list _messages
        +__new__(cls)
        -_initialiser()
        +enregistrer(message)
        +afficher()
        +vider()
    }
```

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
        for message in self._messages:
            print(message)

    def vider(self):
        self._messages.clear()

assert Journal() is Journal()
```

- `_instance` : attribut de classe (statique, représenté par un soulignement en UML sur papier).
- `__new__` : contrôle la création de l'objet.
- `_initialiser()` : exécutée une seule fois, dans le cas séquentiel.
- Ne pas réinitialiser la liste dans `__init__`, qui peut être rappelée à chaque construction.
- En contexte multithread, protéger la création de l'instance par un verrou.

**SOLID :** aucun principe directement garanti par le Singleton.

## 5. Stratégie — Comportemental

```mermaid
classDiagram
    class Catalogue {
        -StrategieTri _strategie
        +changer_strategie(strategie)
        +trier() list
    }
    class StrategieTri {
        <<abstract>>
        +trier(produits)* list
    }
    Catalogue "0..*" --> "1" StrategieTri
    StrategieTri <|-- TrierNom
    StrategieTri <|-- TrierPrix
```

Extrait de Catalogue :

```python
def changer_strategie(self, strategie):
    self._strategie = strategie

def trier(self):
    return self._strategie.trier(list(self._produits.values()))
```

Stratégies concrètes :

```python
class TrierNom(StrategieTri):
    def trier(self, produits):
        return sorted(produits, key=lambda p: p.nom.lower())

class TrierPrix(StrategieTri):
    def trier(self, produits):
        return sorted(produits, key=lambda p: p.prix_total())
```

**À mémoriser :** le contexte délègue à la stratégie. Il peut changer d'algorithme sans être recréé.

**SOLID :** OCP et DIP.

## 6. Observateur — Comportemental

```mermaid
classDiagram
    class Sujet {
        <<abstract>>
        +attacher(observateur)*
        +detacher(observateur)*
        +notifier()*
    }
    class Observateur {
        <<abstract>>
        +actualiser(sujet)*
    }
    Sujet <|-- Catalogue
    Catalogue "0..*" --> "0..*" Observateur : notifie
    Observateur <|-- NotificationConsole
    Observateur <|-- NotificationJournal
    NotificationJournal ..> Journal : utilise
```

Extrait de Catalogue :

```python
# Dans __init__ :
self._observateurs: list[Observateur] = []

def attacher(self, observateur):
    if observateur not in self._observateurs:
        self._observateurs.append(observateur)

def detacher(self, observateur):
    if observateur in self._observateurs:
        self._observateurs.remove(observateur)

def notifier(self):
    for obs in list(self._observateurs):
        obs.actualiser(self)

def ajouter(self, composant):
    self._produits[composant.id] = composant
    self.notifier()
```

Observateurs concrets :

```python
class NotificationConsole(Observateur):
    def actualiser(self, sujet):
        print("Catalogue modifié")

class NotificationJournal(Observateur):
    def actualiser(self, sujet):
        Journal().enregistrer("Catalogue modifié")
```

**À mémoriser :** le sujet conserve des observateurs conformes à une abstraction et les notifie lorsque son état change.

**SOLID :** OCP et DIP.

## 7. Comment les cinq patrons collaborent

1. Le Catalogue utilise la **Fabrique** pour créer un ProduitNumerique ou un Bundle.
2. Le **Composite** permet aux bundles de contenir des composants et de calculer leur prix récursivement.
3. Le Catalogue utilise une **Stratégie** pour trier les produits.
4. Lors d'une modification, le Catalogue notifie ses **Observateurs**.
5. NotificationJournal enregistre un message dans le Journal **Singleton**.

## 8. Tableau récapitulatif pour l'examen

| Patron | Catégorie | Mot-clé | SOLID associé |
|---|---|---|---|
| Composite | Structurel | Contenir | LSP, OCP |
| Fabrique | Créateur | Créer | SRP |
| Singleton | Créateur | Instance unique | Aucun directement |
| Stratégie | Comportemental | Interchanger | OCP, DIP |
| Observateur | Comportemental | Notifier | OCP, DIP |

## 9. Symboles UML à mémoriser

```text
Enfant ─────────▷ Parent       Héritage : triangle vide
Tout   ◇──────── Partie       Agrégation : losange blanc
Tout   ◆──────── Partie       Composition : losange noir
Classe ───────── Classe       Association : trait continu
Client - - - - -> Service     Dépendance : flèche pointillée
Classe - - - - ▷ Interface    Réalisation : triangle vide et pointillés
```

| Multiplicité | Signification |
|---|---|
| 1 | Exactement un |
| 0..1 | Facultatif |
| 0..* | Zéro ou plusieurs |
| 1..* | Au moins un |
| * | Zéro ou plusieurs |

| Visibilité | Signification |
|---|---|
| + | Public |
| # | Protégé |
| - | Privé |

En Python, un underscore initial marque par convention un attribut interne.

**Astuce :** le triangle d'héritage pointe vers la classe parent ; le losange se place du côté du tout. Les exemples de code sont des extraits pédagogiques et non une application complète.

Pour afficher le diagramme dans VS Code : ouvrir le fichier Markdown, puis Ctrl + Shift + V. Une prise en charge de Mermaid est nécessaire pour le rendu graphique.
