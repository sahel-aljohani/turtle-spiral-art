**English** | [العربية](WALKTHROUGH.ar.md)

# Code Walkthrough — Turtle Spiral Art

`src/spiral_art.py` has four parts:

| Part | Job |
|---|---|
| `COLORS` | The six colors used in turn |
| `SHAPES` | Menu choice → shape name and turning angle |
| `draw_spiral()` | Draws the spiral for a given angle |
| `main()` | Shows the menu and starts the drawing |

---

## 1. What is turtle graphics?
`turtle` is a drawing module that comes with Python. Imagine a turtle holding a pen on a sheet of paper:
- `forward(100)` — walk 100 pixels and draw a line
- `left(90)` — turn left by 90 degrees
- `color("red")` — change the pen color

Every shape is built from these simple moves. A square, for example, is "forward, turn 90°" four times.

---

## 2. Settings: colors and shapes
```python
COLORS = ["#12ecf2", "#036668", "#057275", "#045f62", "#0a9599", "#09c9ce"]

SHAPES = {
    '1': ('Hexagonal', 59),
    '2': ('Square-shaped', 91),
}
```
- `COLORS` holds six shades of cyan written as **hex color codes**: `#RRGGBB`, where each pair is the amount of red, green and blue.
- `SHAPES` is a **dictionary**. Each key is a menu choice, and each value is a **tuple** of the shape name and its angle.

Keeping these at the top makes them easy to change: adding a third shape is one new line, for example `'3': ('Triangle', 121)`.

---

## 3. `draw_spiral()` — the drawing
```python
def draw_spiral(angle, steps=180):
    turtle.bgcolor("black")
    pen = turtle.Turtle()
    pen.speed(0)

    for i in range(steps):
        pen.color(COLORS[i % len(COLORS)])
        pen.forward(i * 1.5)
        pen.left(angle)

    pen.hideturtle()
```
- `steps=180` is a **default value**: if no number is given, 180 lines are drawn.
- `bgcolor("black")` makes the background black, so the cyan lines stand out.
- `speed(0)` is the fastest speed (no animation delay).

### Inside the loop
**1. Pick the color:** `COLORS[i % len(COLORS)]`

`%` gives the remainder of a division. With 6 colors:

| i | i % 6 | Color used |
|---|---|---|
| 0 | 0 | first |
| 1 | 1 | second |
| 5 | 5 | sixth |
| 6 | 0 | first again |
| 7 | 1 | second again |

So the colors repeat in order forever, without going past the end of the list.

**2. Draw a longer line:** `forward(i * 1.5)`

Line 0 has length 0, line 1 has 1.5, line 100 has 150 pixels. The lines keep growing, so the shape spreads outward.

**3. Turn:** `left(angle)`

---

## 4. Why 59° and 91°, not 60° and 90°?
This small difference is what makes the drawing a spiral.

- With **exactly 60°**, every 6 lines close a perfect hexagon, and the next hexagon sits at the same angle — the result is straight nested hexagons.
- With **59°**, each turn is 1° short. After 6 lines the turtle is 6° behind where it started, so each new layer is **rotated a little**. Over 180 lines these small rotations add up into a twist.

The same idea gives the square-shaped spiral: **91°** is 1° more than a square's 90°, so each square layer rotates slightly in the other direction.

| Shape | Exact angle | Angle used | Effect |
|---|---|---|---|
| Hexagonal | 60° | 59° | each layer rotates 6° backward |
| Square-shaped | 90° | 91° | each layer rotates 4° forward |

---

## 5. `main()` — the menu
```python
def main():
    print('1) Hexagonal spiral')
    print('2) Square-shaped spiral')
    choice = input('Choose a shape (1 or 2): ').strip()

    name, angle = SHAPES.get(choice, SHAPES['1'])
    turtle.title(name + ' spiral')
    draw_spiral(angle)
    turtle.done()
```
- `SHAPES.get(choice, SHAPES['1'])` looks up the choice; if the user types anything else, it uses the hexagon as a **default**, so the program never crashes.
- `name, angle = ...` is **tuple unpacking**: it puts the two values of the tuple into two variables at once.
- `turtle.title()` sets the window title.
- `turtle.done()` keeps the window open until the user closes it.

---

## 6. A note on the first version
The first version had both spirals in one file, one after the other. Because `turtle.done()` waits until the window is closed, the second spiral never appeared together with the first. Putting the drawing in a function with the angle as a parameter fixed this, and removed the repeated code.
