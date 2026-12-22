"""Singleton + Fabrique : mémoriser les conversions déjà calculées."""
from fabrique import get_convertisseur


class Cache:
    # Attribut de classe : commun à tous les appels Cache().
    _instance = None

    def __new__(cls):
        # __new__ contrôle la création de l'objet ; cls représente la classe.
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialiser()  # Une seule fois !
        return cls._instance

    def _initialiser(self):
        # Ne pas placer cette initialisation dans __init__ sans protection :
        # chaque appel Cache() effacerait alors le dictionnaire.
        self._resultats: dict[tuple[str, str, str], str] = {}
        self._coups = 0

    def convertir(self, format_entree: str, format_sortie: str, contenu: str) -> str:
        # Tuple immuable et hachable : identifie précisément la conversion.
        cle = (format_entree, format_sortie, contenu)

        # HIT : résultat déjà calculé, même s'il s'agit d'une chaîne vide.
        if cle in self._resultats:
            self._coups += 1
            return self._resultats[cle]

        # MISS : la fabrique sélectionne et instancie le bon convertisseur.
        convertisseur = get_convertisseur(format_entree, format_sortie)
        resultat = convertisseur.convertir(contenu)

        # Seuls les résultats obtenus sans exception sont mémorisés.
        self._resultats[cle] = resultat
        return resultat

    def taille(self) -> int:
        return len(self._resultats)

    def vider(self) -> None:
        # Efface les résultats, mais conserve le compteur historique.
        self._resultats.clear()

    def statistiques(self) -> int:
        """Bonus : nombre total de conversions évitées."""
        return self._coups
