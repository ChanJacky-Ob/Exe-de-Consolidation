"""Registre unique des jobs en attente : Singleton et ordre FIFO."""
import threading
from job import Job
from workers import Worker


class FileAttente:
    _instance = None
    _verrou_classe = threading.Lock()

    def __new__(cls):
        # Le verrou de classe empêche deux threads de créer deux instances.
        with cls._verrou_classe:
            if cls._instance is None:
                instance = super().__new__(cls)
                instance._initialiser()
                cls._instance = instance
            return cls._instance

    def _initialiser(self):
        # Une seule initialisation : pas de remise à zéro à chaque FileAttente().
        self._jobs: list[Job] = []
        # Verrou d'instance : protège l'accès à la liste partagée.
        self._verrou_jobs = threading.Lock()
        # Un seul traitement à la fois, même si plusieurs threads en demandent.
        self._verrou_traitement = threading.Lock()

    def soumettre(self, job: Job) -> None:
        with self._verrou_jobs:
            self._jobs.append(job)  # Ajout à la fin de la liste.

    def traiter_prochain(self, worker: Worker) -> str | None:
        with self._verrou_traitement:
            with self._verrou_jobs:
                if not self._jobs:
                    return None
                job = self._jobs.pop(0)  # FIFO : retirer le premier job.

            # Injection de dépendance : le worker est fourni par le client.
            # Ne pas conserver le verrou de la liste pendant la conversion :
            # les autres modules peuvent continuer à soumettre des jobs.
            return worker.traiter(job)

    def nb_en_attente(self) -> int:
        with self._verrou_jobs:
            return len(self._jobs)
