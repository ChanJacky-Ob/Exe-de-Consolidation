"""Patron Fabrique : centralise la création des convertisseurs."""
from convertisseurs import ConvertisseurCSVversJSON, ConvertisseurJSONversCSV

from convertisseurs import ConvertisseurCSVversJSON, ConvertisseurJSONversCSV


# Clé : tuple (format_entree, format_sortie)
# Valeur : référence à une classe
CONVERTISSEURS = {
    ("csv", "json"): ConvertisseurCSVversJSON,
    ("json", "csv"): ConvertisseurJSONversCSV,
}


def get_convertisseur(format_entree: str, format_sortie: str):

    cle = (format_entree, format_sortie)

    # Chercher la classe correspondant à la clé
    classe = CONVERTISSEURS.get(cle)

    if classe is None:
        raise ValueError(
            f"Conversion non supportée : {format_entree} → {format_sortie}."
        )

    # Instancier la classe trouvée
    return classe()
def get_convertisseur2(format_entree: str, format_sortie: str):
    # Les parenthèses créent une instance, et non une référence à la classe.
    if format_entree == "csv" and format_sortie == "json":
        return ConvertisseurCSVversJSON()

    if format_entree == "json" and format_sortie == "csv":
        return ConvertisseurJSONversCSV()

    # Contrat de la fabrique : type inconnu = exception, pas None.
    raise ValueError(
        f"Conversion non supportée : {format_entree} → {format_sortie}."
    )
