"""Les convertisseurs du code de départ (bibliothèque standard Python)."""
import csv
import io
import json


class ConvertisseurCSVversJSON:
    def convertir(self, contenu: str) -> str:
        # DictReader transforme chaque ligne CSV en dictionnaire.
        lecteur = csv.DictReader(io.StringIO(contenu))
        return json.dumps(list(lecteur), ensure_ascii=False)


class ConvertisseurJSONversCSV:
    def convertir(self, contenu: str) -> str:
        donnees = json.loads(contenu)
        if not donnees:
            return ""
        sortie = io.StringIO()
        writer = csv.DictWriter(
            sortie, fieldnames=donnees[0].keys(), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(donnees)
        return sortie.getvalue()
