**English** | [العربية](README.ar.md)

# Turtle Spiral Art

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Turtle](https://img.shields.io/badge/Graphics-turtle-2E8B57?style=flat)

Colorful spiral shapes drawn with Python's built-in `turtle` graphics module. Pick a shape, and the turtle draws 180 lines that grow longer and turn by almost the same angle each time, which creates a twisting spiral.

| Hexagonal spiral (59°) | Square-shaped spiral (91°) |
|---|---|
| ![Hexagonal spiral](screenshots/hexagonal.png) | ![Square-shaped spiral](screenshots/square.png) |

## How it works
- Each step draws a line **1.5 × the step number** long, so the lines keep growing.
- After each line the turtle turns left by a fixed angle.
- A hexagon needs 60° turns and a square needs 90°. Using **59°** and **91°** — just off the exact angle — makes each new layer rotate a little, which gives the spiral its twist.
- Six shades of cyan are used in turn, from a list of colors.

## Skills shown
| Area | How it is used |
|---|---|
| Turtle graphics | `forward`, `left`, `color`, `speed`, `bgcolor` |
| Loops | `for` loop with 180 steps |
| Lists and `%` | `COLORS[i % len(COLORS)]` cycles through the colors |
| Dictionaries | `SHAPES` links each menu choice to a name and an angle |
| Functions | `draw_spiral(angle)` draws any shape from its angle |

## Project structure
```
turtle-spiral-art/
├── src/
│   └── spiral_art.py      # menu + drawing function
├── screenshots/
│   ├── hexagonal.png
│   └── square.png
└── docs/
    ├── WALKTHROUGH.md     # step-by-step code explanation
    └── WALKTHROUGH.ar.md
```

## How to run
Requires Python 3 (the `turtle` module is included with Python).
```bash
python src/spiral_art.py
```
Choose `1` for the hexagonal spiral or `2` for the square-shaped spiral. Close the window to exit.

## Code explanation
Read the step-by-step explanation in **[docs/WALKTHROUGH.md](docs/WALKTHROUGH.md)**.

## Ideas for improvement
- Let the user type any angle and number of steps
- Add more color themes
- Save the drawing as an image

---
*Personal project — Information Systems, Taibah University.*
