"""
Zadanie 2.(0.5pkt) Zmodyfikuj powyższy program w ten sposób, by poszczególne piksele pojawiały
się w losowej kolejności, każdy piksel powinien być narysowany dokładnie raz. Użyj tracer(0,0) i
wykonuj co jakiś czas update, żeby uzyskać ciekawy wizualnie efekt i żeby całe rysowanie nie trwało
zbyt długo.
"""

# Importujemy funkcje Turtle potrzebne do rysowania.
from turtle import fd, pendown, penup, rt, tracer, speed, goto, color, begin_fill, end_fill, update

# Moduł random pozwala wymieszać kolejność pikseli.
import random


# Wczytujemy obraz: każdy wiersz pliku staje się listą pikseli.
with open("obrazek.txt", "r") as plik:
    obraz = [linia.strip().split() for linia in plik.readlines()]

# Wyłączamy automatyczne odświeżanie; ekran odświeżamy ręcznie przez update().
tracer(0, 1)
speed(0)  # Ustawiamy najszybsze rysowanie.


def kwadrat(x, y, bok, kolor):
    """Rysuje wypełniony kwadrat w podanym miejscu i kolorze."""
    penup()          # Przenosimy pisak bez rysowania linii.
    goto(x, y)
    pendown()
    color(kolor)
    begin_fill()

    # Rysujemy cztery boki kwadratu.
    for _ in range(4):
        fd(bok)
        rt(90)

    end_fill()


def rysuj_obraz(obraz, bok):
    """Rysuje wszystkie piksele obrazu w losowej kolejności."""
    pozycje = []

    # Zapisujemy pozycję każdego piksela jako numer wiersza i kolumny.
    for i in range(len(obraz)):
        for j in range(len(obraz[i])):
            pozycje.append((i, j))

    random.shuffle(pozycje)  # Mieszamy kolejność pozycji.

    licznik = 0

    # Rysujemy piksele według wymieszanej listy pozycji.
    for i, j in pozycje:
        piksel = obraz[i][j]

        # Zamieniamy tekst, np. "(255, 0, 0)", na kolor w zakresie 0–1.
        kolor = tuple(kanal / 255 for kanal in eval(piksel))

        # Wyliczamy położenie piksela na ekranie.
        x = j * bok
        y = -i * bok

        kwadrat(x, y, bok, kolor)

        # Co 100 pikseli odświeżamy ekran, aby zobaczyć postęp rysowania.
        licznik += 1
        if licznik == 100:
            update()
            licznik = 0

    update()  # Wyświetlamy pozostałe piksele.


bok = 5
rysuj_obraz(obraz, bok)

update()  # Końcowe odświeżenie ekranu.
input("")  # Czekamy na Enter, żeby program od razu się nie zakończył.