"""
ZADANIE 1: FIFO - Kolejka w drukarni

Wyobraź sobie, że zarządzasz kolejką zadań do druku w drukarni.
Dokumenty są drukowane w kolejności, w jakiej zostały dodane (FIFO - First In, First Out).

Twoim zadaniem jest zaimplementowanie klasy KolejkaDruku z następującymi metodami:

1. __init__(self) - inicjalizuje pustą kolejkę (użyj listy)
2. dodaj(self, dokument) - dodaje dokument na koniec kolejki
3. drukuj(self) - usuwa i zwraca pierwszy dokument z kolejki (lub None jeśli pusta)
4. pokaz(self) - wyświetla wszystkie dokumenty w kolejce
5. rozmiar(self) - zwraca liczbę dokumentów w kolejce

Wskazówka:
- Dodawanie na koniec: lista.append(element)
- Usuwanie z początku: lista.pop(0)
"""


class KolejkaDruku:
    """Klasa reprezentująca kolejkę drukowania (FIFO)."""

    def __init__(self):
        """Inicjalizuje pustą kolejkę."""
        # TODO: Zainicjalizuj pustą listę do przechowywania dokumentów
        pass

    def dodaj(self, dokument):
        """Dodaje dokument na koniec kolejki."""
        # TODO: Zaimplementuj metodę
        pass

    def drukuj(self):
        """Usuwa i zwraca pierwszy dokument z kolejki. Zwraca None jeśli pusta."""
        # TODO: Zaimplementuj metodę
        pass

    def pokaz(self):
        """Wyświetla wszystkie dokumenty w kolejce."""
        # TODO: Zaimplementuj metodę
        pass

    def rozmiar(self):
        """Zwraca liczbę dokumentów w kolejce."""
        # TODO: Zaimplementuj metodę
        pass


# --- Testy ---
if __name__ == "__main__":
    kolejka = KolejkaDruku()

    # Dodajemy dokumenty do kolejki
    kolejka.dodaj("CV_Jan_Kowalski.pdf")
    kolejka.dodaj("Raport_2024.docx")
    kolejka.dodaj("Zdjecie.jpg")

    print("Kolejka po dodaniu 3 dokumentów:")
    kolejka.pokaz()
    print(f"Liczba dokumentów: {kolejka.rozmiar()}")

    print("\nDrukujemy pierwszy dokument...")
    wydrukowany = kolejka.drukuj()
    print(f"Wydrukowano: {wydrukowany}")

    print("\nKolejka po wydrukowaniu:")
    kolejka.pokaz()

    print("\nDodajemy nowy dokument...")
    kolejka.dodaj("Faktura.pdf")
    kolejka.pokaz()

    print("\nDrukujemy wszystkie pozostałe dokumenty:")
    while kolejka.rozmiar() > 0:
        print(f"  Drukuję: {kolejka.drukuj()}")

    print("\nPróba drukowania z pustej kolejki:")
    wynik = kolejka.drukuj()
    print(f"Wynik: {wynik}")
