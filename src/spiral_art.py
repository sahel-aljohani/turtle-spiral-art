"""
Turtle Spiral Art
Draws colorful spiral shapes with Python's turtle graphics.
"""

import turtle

# Six shades of cyan, used in turn
COLORS = ["#12ecf2", "#036668", "#057275", "#045f62", "#0a9599", "#09c9ce"]

# Shape name and turning angle; an angle just off 60 or 90 makes the spiral twist
SHAPES = {
    '1': ('Hexagonal', 59),
    '2': ('Square-shaped', 91),
}


def draw_spiral(angle, steps=180):
    turtle.bgcolor("black")
    pen = turtle.Turtle()
    pen.speed(0)  # fastest drawing speed

    for i in range(steps):
        pen.color(COLORS[i % len(COLORS)])
        pen.forward(i * 1.5)  # each line is a little longer than the last
        pen.left(angle)

    pen.hideturtle()


def main():
    print('1) Hexagonal spiral')
    print('2) Square-shaped spiral')
    choice = input('Choose a shape (1 or 2): ').strip()

    name, angle = SHAPES.get(choice, SHAPES['1'])
    turtle.title(name + ' spiral')
    draw_spiral(angle)
    turtle.done()  # keep the window open until it is closed


if __name__ == '__main__':
    main()
