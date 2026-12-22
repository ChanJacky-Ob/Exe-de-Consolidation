import json
import unittest
from unittest.mock import patch
from cache import Cache
from fabrique import get_convertisseur
from convertisseurs import ConvertisseurCSVversJSON, ConvertisseurJSONversCSV


class TestCache(unittest.TestCase):
    def setUp(self):
        self.cache = Cache()
        self.cache.vider()
        self.coups_initial = self.cache.statistiques()
        self.csv = "nom,ville\nAlice,Montréal\nBob,Québec\n"

    def test_singleton(self):
        self.assertIs(self.cache, Cache())

    def test_persistance(self):
        self.cache.convertir("csv", "json", self.csv)
        self.assertEqual(Cache().taille(), 1)

    def test_fabrique(self):
        self.assertIsInstance(get_convertisseur("csv", "json"), ConvertisseurCSVversJSON)
        self.assertIsInstance(get_convertisseur("json", "csv"), ConvertisseurJSONversCSV)

    def test_conversion(self):
        resultat = self.cache.convertir("csv", "json", self.csv)
        self.assertEqual(json.loads(resultat)[0]["ville"], "Montréal")
        self.assertEqual(self.cache.convertir("json", "csv", resultat), self.csv)
        self.assertEqual(self.cache.taille(), 2)

    def test_hit_sans_reconversion(self):
        original = get_convertisseur("csv", "json")
        with patch("cache.get_convertisseur", return_value=original) as fabrique:
            r1 = self.cache.convertir("csv", "json", self.csv)
            r2 = self.cache.convertir("csv", "json", self.csv)
            fabrique.assert_called_once_with("csv", "json")
        self.assertEqual(r1, r2)
        self.assertEqual(self.cache.taille(), 1)
        self.assertEqual(self.cache.statistiques() - self.coups_initial, 1)

    def test_contenu_different(self):
        self.cache.convertir("csv", "json", self.csv)
        self.cache.convertir("csv", "json", self.csv + "Eva,Laval\n")
        self.assertEqual(self.cache.taille(), 2)

    def test_resultat_vide(self):
        self.assertEqual(self.cache.convertir("json", "csv", "[]"), "")
        self.assertEqual(self.cache.convertir("json", "csv", "[]"), "")
        self.assertEqual(self.cache.statistiques() - self.coups_initial, 1)

    def test_vider(self):
        self.cache.convertir("csv", "json", self.csv)
        self.cache.convertir("csv", "json", self.csv)
        self.cache.vider()
        self.assertEqual(self.cache.taille(), 0)
        self.assertEqual(self.cache.statistiques() - self.coups_initial, 1)

    def test_format_invalide(self):
        with self.assertRaisesRegex(ValueError, "Conversion non supportée : csv → xml."):
            self.cache.convertir("csv", "xml", self.csv)
        self.assertEqual(self.cache.taille(), 0)

    def test_exceptions_non_memorisees(self):
        with self.assertRaises(ValueError):
            self.cache.convertir("json", "csv", "JSON invalide")
        self.assertEqual(self.cache.taille(), 0)
