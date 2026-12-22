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


def creer_notification(canal: str) -> Notification:
    # Les parenthèses créent une INSTANCE du produit concret.
    if canal == "console":
        return NotificationConsole()
    if canal == "courriel":
        return NotificationCourriel()
    if canal == "sms":
        return NotificationSMS()

    # Un canal inconnu n'est pas une notification : lever une exception.
    raise ValueError(
        f'Canal inconnu : "{canal}". Canaux disponibles : console, courriel, sms.'
    )
