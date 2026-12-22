"""Patron Fabrique : centralise la création des convertisseurs."""
from convertisseurs import ConvertisseurCSVversJSON, ConvertisseurJSONversCSV


def get_convertisseur(format_entree: str, format_sortie: str):
    # Les parenthèses créent une instance, et non une référence à la classe.
    if format_entree == "csv" and format_sortie == "json":
        return ConvertisseurCSVversJSON()

    if format_entree == "json" and format_sortie == "csv":
        return ConvertisseurJSONversCSV()

    # Contrat de la fabrique : type inconnu = exception, pas None.
    raise ValueError(
        f"Conversion non supportée : {format_entree} → {format_sortie}."
    )
