import turtle as r
import random

r.bgcolor("black")
r.title("StudyMutch")
r.speed(0)
r.width(3)

# Daftar warna untuk membuat desain lebih menarik
colors = ["aqua", "magenta", "yellow", "cyan", "lime", "orange", "violet"]

def forum(x, color):
    r.pencolor(color)
    r.circle(100, x)
    r.penup()
    r.goto(0, 0)
    r.pendown()
    r.circle(-100, x)

def leaf(angle):
    r.setheading(angle)
    for i in range(0, 140, 10):
        # Memilih warna acak dari daftar colors
        color = random.choice(colors)
        forum(i, color)

# Membuat pola yang lebih kompleks
for _ in range(4):
    leaf(0)
    leaf(90)
    leaf(180)
    leaf(270)

# Menambahkan elemen dekoratif di tengah
r.penup()
r.goto(0, 0)
r.pendown()
r.pencolor("white")
r.dot(50)

# Menambahkan teks
r.penup()
r.goto(0, -150)
r.pendown()
r.pencolor("white")
r.write("StudyMutch", align="center", font=("Arial", 16, "bold"))

# Menambahkan border dekoratif
r.penup()
r.goto(-200, -200)
r.pendown()
r.pencolor("aqua")
for _ in range(4):
    r.forward(400)
    r.left(90)

r.hideturtle()
r.exitonclick()