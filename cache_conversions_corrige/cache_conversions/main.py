"""Démonstration correspondant exactement à l'énoncé."""
from cache import Cache


def main():
    cache = Cache()
    csv_brut = "nom,ville\nAlice,Montréal\nBob,Québec\n"

    # Première conversion — calculée.
    r1 = cache.convertir("csv", "json", csv_brut)
    print(f"Taille du cache après 1re conversion : {cache.taille()}")

    # Même conversion — récupérée du cache.
    r2 = cache.convertir("csv", "json", csv_brut)
    print(f"Taille du cache après 2e  conversion : {cache.taille()}")
    print(f"Résultats identiques : {r1 == r2}")

    # Conversion différente.
    cache.convertir("json", "csv", r1)
    print(f"Taille du cache après 3e  conversion : {cache.taille()}")

    cache.vider()
    print(f"Taille du cache après vider()        : {cache.taille()}")

    try:
        cache.convertir("csv", "xml", csv_brut)
    except ValueError as e:
        print(f"Erreur : {e}")


if __name__ == "__main__":
    main()
