import io
import json
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from file_attente import FileAttente
from job import Job
from workers import Worker, WorkerConsole, WorkerConvertisseur


class WorkerTest(Worker):
    """Faux worker : permet de vérifier l'ordre sans vraie conversion."""
    def traiter(self, job):
        return str(job.id)


class TestFileAttente(unittest.TestCase):
    def setUp(self):
        self.file = FileAttente()
        # Nettoyer l'instance partagée entre les tests.
        while self.file.traiter_prochain(WorkerTest()) is not None:
            pass

    def test_singleton(self):
        self.assertIs(self.file, FileAttente())

    def test_singleton_threads(self):
        with ThreadPoolExecutor(max_workers=8) as pool:
            instances = list(pool.map(lambda _: FileAttente(), range(40)))
        self.assertTrue(all(i is self.file for i in instances))

    def test_job_horodatage(self):
        self.assertIsNotNone(Job(1, "csv", "json", "").soumis_le)

    def test_persistance(self):
        self.file.soumettre(Job(1, "csv", "json", ""))
        self.assertEqual(FileAttente().nb_en_attente(), 1)

    def test_fifo(self):
        for i in range(1, 4):
            self.file.soumettre(Job(i, "csv", "json", ""))
        worker = WorkerTest()
        self.assertEqual(self.file.nb_en_attente(), 3)
        self.assertEqual([self.file.traiter_prochain(worker) for _ in range(3)], ["1", "2", "3"])
        self.assertEqual(self.file.nb_en_attente(), 0)

    def test_vide(self):
        self.assertIsNone(self.file.traiter_prochain(WorkerTest()))

    def test_worker_abstrait(self):
        with self.assertRaises(TypeError):
            Worker()

    def test_console(self):
        self.file.soumettre(Job(1, "csv", "json", ""))
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            resultat = self.file.traiter_prochain(WorkerConsole())
        attendu = "[WorkerConsole] Traitement du job #1 : csv → json"
        self.assertEqual(resultat, attendu)
        self.assertEqual(buffer.getvalue(), attendu + "\n")

    def test_conversion_csv(self):
        self.file.soumettre(Job(1, "csv", "json", "nom\nAlice\n"))
        self.assertEqual(json.loads(self.file.traiter_prochain(WorkerConvertisseur())), [{"nom": "Alice"}])

    def test_conversion_json(self):
        self.file.soumettre(Job(2, "json", "csv", '[{"nom":"Bob"}]'))
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.assertEqual(self.file.traiter_prochain(WorkerConvertisseur()), "nom\nBob\n")
        self.assertEqual(buffer.getvalue(), "")

    def test_exception_conversion(self):
        self.file.soumettre(Job(3, "csv", "xml", ""))
        with self.assertRaisesRegex(ValueError, "Conversion non supportée"):
            self.file.traiter_prochain(WorkerConvertisseur())
        self.assertEqual(self.file.nb_en_attente(), 0)

    def test_soumission_concurrente(self):
        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(lambda i: self.file.soumettre(Job(i, "csv", "json", "")), range(50)))
        self.assertEqual(self.file.nb_en_attente(), 50)
        resultats = [self.file.traiter_prochain(WorkerTest()) for _ in range(50)]
        self.assertEqual(set(resultats), {str(i) for i in range(50)})

    def test_soumission_pendant_traitement(self):
        commence = threading.Event()
        terminer = threading.Event()

        class WorkerLent(Worker):
            def traiter(self, job):
                commence.set()
                terminer.wait(timeout=5)
                return str(job.id)

        self.file.soumettre(Job(1, "csv", "json", ""))
        with ThreadPoolExecutor(max_workers=2) as pool:
            traitement = pool.submit(self.file.traiter_prochain, WorkerLent())
            try:
                self.assertTrue(commence.wait(timeout=2))
                pool.submit(self.file.soumettre, Job(2, "csv", "json", "")).result(timeout=2)
                self.assertEqual(self.file.nb_en_attente(), 1)
            finally:
                terminer.set()
            self.assertEqual(traitement.result(timeout=2), "1")
