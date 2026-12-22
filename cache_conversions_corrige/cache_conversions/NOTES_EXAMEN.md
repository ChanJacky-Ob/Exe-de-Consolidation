# Aide-mémoire — Singleton et Fabrique

## Partie A — réponses
1. Singleton : tous les modules utilisant la même classe dans le même processus
   partagent les résultats. Sinon, ils reconvertissent les mêmes contenus.
2. Format non pris en charge : la fabrique lève ValueError.
3. Clé : (format_entree, format_sortie, contenu). Tuple de chaînes, donc hachable.
4. Pseudo-code : construire la clé ; si elle existe, incrémenter les coups
   et retourner le résultat ; sinon créer le convertisseur, convertir,
   mémoriser le résultat et le retourner.

## UML

```mermaid
classDiagram
    Cache ..> Fabrique : utilise
    Fabrique ..> ConvertisseurCSVversJSON : crée
    Fabrique ..> ConvertisseurJSONversCSV : crée
    class Cache {
        <<Singleton>>
        -_instance : Cache
        #_resultats : dict
        #_coups : int
        +__new__(cls) Cache
        #_initialiser()
        +convertir(entree, sortie, contenu) str
        +taille() int
        +vider()
        +statistiques() int
    }
    class Fabrique {
        <<module>>
        +get_convertisseur(entree, sortie)
    }
    class ConvertisseurCSVversJSON {
        +convertir(contenu) str
    }
    class ConvertisseurJSONversCSV {
        +convertir(contenu) str
    }
```

La Fabrique est une fonction dans un module, pas une classe réelle.

## Algorithme

```mermaid
flowchart TD
    A[Construire la clé] --> B{Clé présente ?}
    B -->|Oui| C[Incrémenter les coups]
    C --> D[Retourner le résultat mémorisé]
    B -->|Non| E[Fabrique : sélectionner et instancier]
    E --> F[Convertir]
    F --> G[Mémoriser et retourner le résultat]
```

## Code à mémoriser
| Code | Rôle |
|---|---|
| _instance = None | Attribut de classe |
| def __new__(cls) | Contrôler la création |
| if cls._instance is None | Vérifier si l'objet existe |
| cls._instance = super().__new__(cls) | Créer une seule fois |
| cls._instance._initialiser() | Initialiser l'objet |
| return cls._instance | Retourner la même instance |
| a is b | Vrai si même objet |
| cle = (entree, sortie, contenu) | Clé composée |
| if cle in self._resultats | Tester la présence |
| self._resultats[cle] | Lire la valeur |
| self._resultats[cle] = resultat | Mémoriser |
| len(self._resultats) | Compter |
| self._resultats.clear() | Vider |
| self._coups += 1 | Incrémenter les hits |
| return ConvertisseurCSVversJSON() | Retourner un objet |
| raise ValueError(...) | Signaler une conversion invalide |

## SOLID
- SRP : cache mémorise, fabrique crée, convertisseurs convertissent.
- OCP : ajouter une conversion ne nécessite pas de modifier Cache, mais la fabrique
  actuelle doit être modifiée.
- Le cache ne dépend pas directement des classes concrètes de conversion.
  Pour un DIP explicite, on pourrait définir une interface Convertisseur.

## Pièges
- Initialisation dans __init__ sans protection : efface le cache à chaque appel.
- return ConvertisseurCSVversJSON sans parenthèses : retourne la classe.
- Clé = contenu seulement : collision entre différentes combinaisons de formats.
- if self._resultats.get(cle) : une chaîne vide est évaluée comme fausse ;
  préférer if cle in self._resultats.
- Cache() dans deux modules : même objet si la même classe est importée normalement.
- Ne pas augmenter le compteur de hits lorsqu'une conversion est calculée.
- Un échec de conversion ne doit pas être enregistré comme résultat.
