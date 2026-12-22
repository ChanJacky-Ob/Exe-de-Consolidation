"""Stratégies interchangeables de traitement des jobs."""
from abc import ABC, abstractmethod
from job import Job
from fabrique import get_convertisseur


class Worker(ABC):
    @abstractmethod
    def traiter(self, job: Job) -> str:
        pass


class WorkerConsole(Worker):
    def traiter(self, job: Job) -> str:
        # Afficher ET retourner le même message (contrat demandé).
        message = (
            f"[WorkerConsole] Traitement du job #{job.id} : "
            f"{job.format_entree} → {job.format_sortie}"
        )
        print(message)
        return message


class WorkerConvertisseur(Worker):
    """Bonus : conversion réelle, sans affichage."""

    def traiter(self, job: Job) -> str:
        # La fabrique décide de la classe concrète à instancier.
        convertisseur = get_convertisseur(job.format_entree, job.format_sortie)
        return convertisseur.convertir(job.contenu)
