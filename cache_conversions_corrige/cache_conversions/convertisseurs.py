import csv
import io
import json
from abc import ABC, abstractmethod


# Classe abstraite : contrat commun
class Convertisseur(ABC):

    @abstractmethod
    def convertir(self, contenu: str) -> str:
        pass


# Convertisseur concret CSV vers JSON
class ConvertisseurCSVversJSON(Convertisseur):

    def convertir(self, contenu: str) -> str:
        lecteur = csv.DictReader(io.StringIO(contenu))

        return json.dumps(list(lecteur), ensure_ascii=False)


# Convertisseur concret JSON vers CSV
class ConvertisseurJSONversCSV(Convertisseur):

    def convertir(self, contenu: str) -> str:
        donnees = json.loads(contenu)

        if not donnees:
            return ""

        sortie = io.StringIO()

        writer = csv.DictWriter(
            sortie,
            fieldnames=donnees[0].keys(),
            lineterminator="\n"
        )

        writer.writeheader()
        writer.writerows(donnees)

        return sortie.getvalue()
