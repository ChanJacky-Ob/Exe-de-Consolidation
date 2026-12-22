# Aide-mémoire — Exercices 1 et 2

## Exercice 1 — Partie A

1. Avant correction, nb_messages() affiche 0, alors qu'on attend 3 :
   chaque appel Journal() crée un objet avec sa propre liste vide.
2. Les deux journaux ne sont pas le même objet : le journal du programme
   principal ne peut pas consulter leurs messages.
3. Singleton : un attribut de classe _instance mémorise l'objet unique.
   __new__ le crée et l'initialise uniquement s'il n'existe pas encore ;
   les appels suivants retournent cette même instance.
4. Dans une console Python depuis exercice1 :
   a = Journal(); b = Journal(); print(a is b).
   Résultat attendu True, sans modifier main.py.

## UML Singleton

```mermaid
classDiagram
    class Journal {
        <<Singleton>>
        #_instance : Journal
        #_messages : list
        +__new__(cls) Journal
        #_initialiser()
        +enregistrer(message)
        +afficher()
        +nb_messages() int
        +vider()
    }
```

## Exercice 2 — Partie A

1. Sans fabrique, le code client ferait :
```python
if canal == "console":
    notif = NotificationConsole()
elif canal == "courriel":
    notif = NotificationCourriel()
elif canal == "sms":
    notif = NotificationSMS()
else:
    raise ValueError("Canal inconnu")
notif.envoyer(destinataire, message)
```
   Problème : chaque client doit connaître les produits concrets et répéter
   la logique de sélection.
2. Slack : sans fabrique, modifier tous les clients qui choisissent le
   canal ; avec fabrique, créer NotificationSlack et ajouter le cas à la
   fonction creer_notification (et fournir sa configuration au client).
3. Contrat commun = Notification ; produits = NotificationConsole,
   NotificationCourriel et NotificationSMS ; fabrique = creer_notification.
4. Un str comme "console", "courriel", "sms". Canal inconnu : ValueError.

Bonus : aucune classe FabriqueNotification n'est obligatoire. Une fonction
qui encapsule le choix et l'instanciation est une fabrique simple.
La fonction à conditions doit toutefois être modifiée pour les nouveaux canaux.

## UML Fabrique

```mermaid
classDiagram
    Notification <|-- NotificationConsole
    Notification <|-- NotificationCourriel
    Notification <|-- NotificationSMS
    Fabrique ..> NotificationConsole : crée
    Fabrique ..> NotificationCourriel : crée
    Fabrique ..> NotificationSMS : crée
    class Notification {
        <<abstract>>
        +envoyer(destinataire, message)
    }
    class NotificationConsole {
        +envoyer(destinataire, message)
    }
    class NotificationCourriel {
        +envoyer(destinataire, message)
    }
    class NotificationSMS {
        +envoyer(destinataire, message)
    }
    class Fabrique {
        <<module>>
        +creer_notification(canal) Notification
    }
```

Fabrique représente la fonction du module notifications.py, pas une classe.

## À mémoriser

| Code | Rôle |
|---|---|
| _instance = None | Attribut de classe |
| def __new__(cls) | Contrôle la création |
| if cls._instance is None | Vérifie l'existence |
| super().__new__(cls) | Crée l'objet |
| cls._instance._initialiser() | Initialise une seule fois |
| return cls._instance | Retourne l'instance unique |
| a is b | Même objet en mémoire |
| self._messages.append(msg) | Ajoute |
| self._messages.clear() | Vide |
| ABC | Classe abstraite |
| @abstractmethod | Impose une méthode |
| return NotificationSMS() | Retourne une instance |
| raise ValueError(...) | Canal invalide |
| notif.envoyer(...) | Polymorphisme |

## Pièges et SOLID

- Une initialisation non protégée dans __init__ efface les messages à chaque appel.
- return NotificationSMS (sans parenthèses) renvoie la classe.
- Ne pas retourner None pour un canal invalide.
- Ne pas coder le destinataire en dur : utiliser le paramètre destinataire.
- SRP : la création et l'envoi ont des responsabilités distinctes.
- OCP : le code client utilise la même interface malgré les nouveaux canaux,
  mais la fabrique à if elle-même doit être étendue/modifiée.
- DIP : le client peut manipuler l'abstraction Notification.
- Singleton ne garantit pas automatiquement les principes SOLID.
