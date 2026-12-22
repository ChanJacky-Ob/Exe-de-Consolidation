"""Démonstration du worker qui effectue les conversions."""
from file_attente import FileAttente
from job import Job
from workers import WorkerConvertisseur


if __name__ == "__main__":
    file = FileAttente()
    file.soumettre(Job(1, "csv", "json", "nom,ville\nAlice,Montréal\n"))
    file.soumettre(Job(2, "json", "csv", '[{"nom":"Bob","ville":"Québec"}]'))

    worker = WorkerConvertisseur()
    while (resultat := file.traiter_prochain(worker)) is not None:
        # C'est le client qui affiche, pas WorkerConvertisseur.
        print(resultat)
