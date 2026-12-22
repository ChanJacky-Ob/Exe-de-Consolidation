import pytest
from journal import Journal


@pytest.fixture(autouse=True)
def journal_vide():
    # Un Singleton persiste entre tests : isoler chaque test.
    Journal().vider()
    yield
    Journal().vider()


def test_instance_unique():
    assert Journal() is Journal()


def test_messages_partages(capsys):
    def ecrire():
        Journal().enregistrer("Conversion réussie")

    def consulter():
        assert Journal().nb_messages() == 1
        Journal().afficher()

    ecrire()
    consulter()
    assert capsys.readouterr().out == "Conversion réussie\n"


def test_vider():
    journal = Journal()
    journal.enregistrer("Test")
    journal.vider()
    assert Journal().nb_messages() == 0
    assert Journal() is journal
