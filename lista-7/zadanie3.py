def ma_polskie_znaki(wyraz):
    # Sprawdza, czy słowo zawiera którąś z polskich liter.
    polskie_znaki = "ąćęłńóśźż"
    return any(znak in polskie_znaki for znak in wyraz.lower())


def liczba_liter(wyraz):
    # Liczy tylko litery, pomijając np. cyfry i znaki interpunkcyjne.
    liczba = 0

    for znak in wyraz:
        if znak.isalpha():
            liczba += 1

    return liczba


def znajdz_fragment(nazwa_pliku):
    # Odczytuje tekst jako UTF-8 i dzieli go na słowa.
    with open(nazwa_pliku, encoding="utf-8") as plik:
        slowa = plik.read().split()

    # Zapamiętuje najlepszy dotychczas fragment i fragment aktualnie sprawdzany.
    najlepszy_fragment = []
    dlugosc_najlepszego = 0
    aktualny_fragment = []
    dlugosc_aktualnego = 0

    for wyraz in slowa:
        if ma_polskie_znaki(wyraz):
            # Słowo z polską literą kończy aktualny fragment.
            if dlugosc_aktualnego > dlugosc_najlepszego:
                najlepszy_fragment = aktualny_fragment.copy()
                dlugosc_najlepszego = dlugosc_aktualnego

            # Zaczyna szukanie następnego fragmentu.
            aktualny_fragment = []
            dlugosc_aktualnego = 0
        else:
            # Dodaje słowo do fragmentu i zwiększa jego długość o liczbę liter.
            aktualny_fragment.append(wyraz)
            dlugosc_aktualnego += liczba_liter(wyraz)

    # Sprawdza fragment na końcu tekstu, który nie został zakończony polską literą.
    if dlugosc_aktualnego > dlugosc_najlepszego:
        najlepszy_fragment = aktualny_fragment
        dlugosc_najlepszego = dlugosc_aktualnego

    # Zwraca fragment jako tekst oraz sumę liter w tym fragmencie.
    return " ".join(najlepszy_fragment), dlugosc_najlepszego


# Wczytuje lekturę, znajduje najdłuższy fragment i wyświetla wynik.
nazwa_pliku = "lektura.txt"
fragment, dlugosc = znajdz_fragment(nazwa_pliku)

print("Długość fragmentu:", dlugosc)
print("Najdłuższy fragment:")
print(fragment)