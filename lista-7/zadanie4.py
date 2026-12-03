from turtle import *


kolory = ["yellow", "gold", "orange", "deeppink"]


def kwadrat(bok):
    begin_fill()
    for _ in range(4):
        fd(bok)
        rt(90)
    end_fill()


def murek(program, bok):
    indeks_koloru = 0

    for komenda in program:
        if komenda == "f":
            kwadrat(bok)
            fd(bok)
        elif komenda == "b":
            kwadrat(bok)
            fd(bok)
        elif komenda == "l":
            bk(bok)
            lt(90)
        elif komenda == "r":
            rt(90)
            fd(bok)
        elif komenda == "m":
            fd(bok)
        elif komenda == "c":
            fillcolor(kolory[indeks_koloru])
            indeks_koloru = (indeks_koloru + 1) % len(kolory)


ht()
tracer(0, 0)

# Kwadrat z czterech kolorowych boków (jak poprzednio).
program_kwadratu = ""
for _ in range(4):
    for _ in range(5):
        program_kwadratu += "cf"
    program_kwadratu += "r"

# Spirala: odcinki o rosnącej długości 2, 3, ..., 17, po każdym skręt,
# a na końcu jeszcze jeden odcinek długości 17 (ogon).
# Kolor zmienia się co pełny obrót (4 odcinki), cyklicznie.
dlugosci = list(range(2, 18)) + [17]
program_spirali = ""
for i, dlugosc in enumerate(dlugosci):
    if i % 4 == 0 and i < 16:
        program_spirali += "c"
    program_spirali += "f" * dlugosc + "r"

penup()
goto(-250, 0)
setheading(0)
pendown()
murek(program_kwadratu, 12)

penup()
goto(-10, 100)
setheading(-90)
pendown()
murek(program_spirali, 12)

update()
input()