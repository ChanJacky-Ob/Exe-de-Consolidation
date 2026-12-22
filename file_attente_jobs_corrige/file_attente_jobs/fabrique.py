from convertisseurs import (
    Convertisseur,
    ConvertisseurCSVversJSON,
    ConvertisseurJSONversCSV
)


CONVERTISSEURS = {
    ("csv", "json"): ConvertisseurCSVversJSON,
    ("json", "csv"): ConvertisseurJSONversCSV
}


def get_convertisseur(
    format_entree: str,
    format_sortie: str
) -> Convertisseur:

    cle = (format_entree, format_sortie)

    if cle not in CONVERTISSEURS:
        raise ValueError(
            f"Conversion non supportée : {format_entree} → {format_sortie}."
        )

    return CONVERTISSEURS[cle]()