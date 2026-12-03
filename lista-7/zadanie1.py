"""
Zadanie 1.(1pkt) Obraz w pliku tekstowym będziemy zapisywać w następujący sposób:
(255,0,0) (255,0,0) (255,0,0)
(255,0,255) (255,255,0) (255,0,0)
(0.0,0,255) (0.0,255,0) (255,0,0)
Każdy wiersz jest wierszem obrazu, opisy pikseli – trójki liczb RGB – nie zawierają spacji.
Napisz program, który wczytuje obraz z pliku i wykorzystując moduł turtle rysuje go na ekranie
(pikselami powinny być kwadraty, o zadanym, niezbyt dużym boku). Wykorzystaj funkcje goto,
pamiętaj również o wywołaniu funkcji tracer(0,1), w celu przyśpieszenia działania programu.
Mini-wskazówka: sprawdź jaką wartość ma wyrażenie eval("(1,2,3,4)").
"""
from turtle import fd, pendown, penup, rt, tracer, speed, goto, color, begin_fill, end_fill, update

# 1: TODO: wczytać obraz z pliku tekstowego, np. "obraz.txt"
with open("obrazek.txt", "r") as plik:
    obraz = [linia.strip().split() for linia in plik.readlines()]

# 2: TODO: zaimportować moduł turtle i ustawić parametry rysowania (tracer, speed, itp.)
tracer(0, 1)
speed(0)

# 3: TODO: napisać funkcję rysującą kwadrat o zadanym kolorze i boku

def kwadrat(x, y, bok, kolor):
    penup()
    goto(x, y)
    pendown()
    color(kolor)
    begin_fill()
    for _ in range(4):
        fd(bok)
        rt(90)
    end_fill()

# 4: TODO: napisać funkcję rysującą obraz na podstawie wczytanych danych

def rysuj_obraz(obraz, bok):
    for i in range(len(obraz)):
        wiersz = obraz[i]
        for j in range(len(wiersz)):
            piksel = wiersz[j]
            kolor = tuple(kanal / 255 for kanal in eval(piksel))
            x = j * bok
            y = -i * bok
            kwadrat(x, y, bok, kolor)


bok = 1
print(obraz)
rysuj_obraz(obraz, bok)
update()
print("Rysowanie zakończone.")
input("Naciśnij Enter, aby zakończyć...")