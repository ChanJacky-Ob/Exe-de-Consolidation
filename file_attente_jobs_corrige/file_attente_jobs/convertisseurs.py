import json
import csv
import io

from abc import ABC, abstractmethod


# Modèle abstrait commun
class Convertisseur(ABC):

    @abstractmethod
    def convertir(self, contenu: str) -> str:
        pass


# Classe concrète : CSV vers JSON
class ConvertisseurCSVversJSON(Convertisseur):

    def convertir(self, contenu: str) -> str:
        lecteur = csv.DictReader(io.StringIO(contenu))
        return json.dumps(list(lecteur), ensure_ascii=False)


# Classe concrète : JSON vers CSV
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