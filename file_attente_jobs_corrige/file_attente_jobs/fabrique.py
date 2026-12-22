"""Fabrique de l'exercice 3, utilisée pour le bonus."""
from convertisseurs import ConvertisseurCSVversJSON, ConvertisseurJSONversCSV


def get_convertisseur(format_entree: str, format_sortie: str):
    if (format_entree, format_sortie) == ("csv", "json"):
        return ConvertisseurCSVversJSON()
    if (format_entree, format_sortie) == ("json", "csv"):
        return ConvertisseurJSONversCSV()
    raise ValueError(f"Conversion non supportée : {format_entree} → {format_sortie}.")
