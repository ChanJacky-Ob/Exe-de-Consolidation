"""Journal partagé : patron Singleton."""


class Journal:
    # Attribut de classe : mémorise l'instance unique.
    _instance = None

    def __new__(cls):
        # __new__ est appelé avant __init__. Créer l'objet une seule fois.
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialiser()
        return cls._instance

    def _initialiser(self):
        # Ne pas réinitialiser cette liste dans __init__ à chaque Journal().
        self._messages = []

    def enregistrer(self, message: str) -> None:
        self._messages.append(message)

    def afficher(self) -> None:
        for msg in self._messages:
            print(msg)

    def nb_messages(self) -> int:
        return len(self._messages)

    def vider(self) -> None:
        """Bonus : vider la liste sans recréer le Singleton."""
        self._messages.clear()
