import unittest
import io
from contextlib import redirect_stdout
from notifications import (Notification, NotificationConsole,
                           NotificationCourriel, NotificationSMS,
                           creer_notification)


class TestNotifications(unittest.TestCase):
    def test_types(self):
        for canal, classe in [
            ("console", NotificationConsole),
            ("courriel", NotificationCourriel),
            ("sms", NotificationSMS),
        ]:
            with self.subTest(canal=canal):
                self.assertIsInstance(creer_notification(canal), classe)

    def test_abstraction(self):
        with self.assertRaises(TypeError):
            Notification()

    def test_canal_inconnu(self):
        with self.assertRaises(ValueError) as erreur:
            creer_notification("fax")
        self.assertEqual(str(erreur.exception),
                         'Canal inconnu : "fax". Canaux disponibles : console, courriel, sms.')

    def test_affichages(self):
        for canal, destinataire, attendu in [
            ("console", "Alice", "[Console] Alice → Test"),
            ("courriel", "alice@example.com", "[Courriel] Envoi à alice@example.com : Test"),
            ("sms", "555-1234", "[SMS] 555-1234 ← Test"),
        ]:
            with self.subTest(canal=canal):
                sortie = io.StringIO()
                with redirect_stdout(sortie):
                    resultat = creer_notification(canal).envoyer(destinataire, "Test")
                self.assertIsNone(resultat)
                self.assertEqual(sortie.getvalue(), attendu + "\n")
