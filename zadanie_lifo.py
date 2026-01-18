"""
ZADANIE 2: LIFO - Stos książek

Wyobraź sobie, że układasz książki jedna na drugiej na biurku.
Możesz wziąć tylko książkę z wierzchu stosu (LIFO - Last In, First Out).

Twoim zadaniem jest zaimplementowanie klasy StosKsiazek z następującymi metodami:

1. __init__(self) - inicjalizuje pusty stos (użyj listy)
2. poloz(self, tytul) - kładzie książkę na wierzch stosu
3. wez(self) - zdejmuje i zwraca książkę z wierzchu stosu (lub None jeśli pusty)
4. wierzch(self) - zwraca tytuł książki na wierzchu (bez zdejmowania), None jeśli pusty
5. pokaz(self) - wyświetla wszystkie książki na stosie (od wierzchu do spodu)
6. jest_pusty(self) - zwraca True jeśli stos jest pusty, False w przeciwnym razie

Wskazówka:
- Dodawanie na wierzch: lista.append(element)
- Usuwanie z wierzchu: lista.pop()
- Podglądanie wierzchu: lista[-1]
"""


class StosKsiazek:
    """Klasa reprezentująca stos książek (LIFO)."""

    def __init__(self):
        """Inicjalizuje pusty stos."""
        # TODO: Zainicjalizuj pustą listę do przechowywania książek
        pass

    def poloz(self, tytul):
        """Kładzie książkę na wierzch stosu."""
        # TODO: Zaimplementuj metodę
        pass

    def wez(self):
        """Zdejmuje i zwraca książkę z wierzchu stosu. Zwraca None jeśli pusty."""
        # TODO: Zaimplementuj metodę
        pass

    def wierzch(self):
        """Zwraca tytuł książki na wierzchu bez zdejmowania. Zwraca None jeśli pusty."""
        # TODO: Zaimplementuj metodę
        pass

    def pokaz(self):
        """Wyświetla wszystkie książki na stosie (od wierzchu do spodu)."""
        # TODO: Zaimplementuj metodę
        pass

    def jest_pusty(self):
        """Zwraca True jeśli stos jest pusty, False w przeciwnym razie."""
        # TODO: Zaimplementuj metodę
        pass


# --- Testy ---
if __name__ == "__main__":
    stos = StosKsiazek()

    # Układamy książki na stosie
    stos.poloz("Python dla początkujących")
    stos.poloz("Algorytmy i struktury danych")
    stos.poloz("Matematyka dyskretna")

    print("Stos po położeniu 3 książek:")
    stos.pokaz()

    print(f"\nKsiążka na wierzchu: {stos.wierzch()}")

    print("\nBierzemy książkę z wierzchu...")
    wzieta = stos.wez()
    print(f"Wzięta książka: {wzieta}")

    print("\nStos po wzięciu książki:")
    stos.pokaz()

    print("\nDokładamy nową książkę...")
    stos.poloz("Bazy danych")
    stos.pokaz()

    print(f"\nCzy stos jest pusty? {stos.jest_pusty()}")

    print("\nZdejmujemy wszystkie książki:")
    while not stos.jest_pusty():
        print(f"  Biorę: {stos.wez()}")

    print(f"\nCzy stos jest pusty? {stos.jest_pusty()}")

    print("\nPróba wzięcia książki z pustego stosu:")
    wynik = stos.wez()
    print(f"Wynik: {wynik}")
