"""Patron Fabrique : notifications simulées, aucun envoi réseau réel."""
from abc import ABC, abstractmethod


class Notification(ABC):
    @abstractmethod
    def envoyer(self, destinataire: str, message: str) -> None:
        pass


class NotificationCourriel(Notification):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"[Courriel] Envoi à {destinataire} : {message}")


class NotificationSMS(Notification):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"[SMS] {destinataire} ← {message}")


class NotificationConsole(Notification):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"[Console] {destinataire} → {message}")


# Les valeurs sont des références aux classes
NOTIFICATIONS = {
    "console": NotificationConsole,
    "courriel": NotificationCourriel,
    "sms": NotificationSMS
}


def creer_notification(canal: str) -> Notification:

    if canal not in NOTIFICATIONS:
        raise ValueError(
            f'Canal inconnu : "{canal}". '
            f'Canaux disponibles : {", ".join(NOTIFICATIONS)}.'
        )

    # Récupérer la classe et créer une instance
    return NOTIFICATIONS[canal]()
