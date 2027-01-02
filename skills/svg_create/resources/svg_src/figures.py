"""The pictures of this book. Every picture is one function here; `python3 figures.py` writes each one
to ../images/NAME.svg. Change a picture here and run again. Never edit ../images/*.svg by hand:
the next run writes it again, and the change is gone.

    cd .svg_src && python3 figures.py     # must end with "0 warnings"
"""
import os
import sys

from kit import *  # the drawing kit: SVG, colours, icons, wrap and tw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "images")
ALL = []


def figure(name, title):
    """Register one picture. name = NNN_snake_case: it is the file name and the link in the pages."""
    def reg(f):
        ALL.append((name, title, f))
        return f
    return reg


def new(title, col=NAVY):
    """A canvas of 1600 x 900 with the title at the top. Every picture gets its own title."""
    s = SVG(900)
    s.r(60, 44, 46, 8, col, 4, box=False)
    s.t(60, 122, title, 48, INK, 700, mw=1480)
    return s


@figure("101_three_steps", "Three steps to a working app")
def _():
    s = new("Three steps to a working app")
    steps = [("find", "Talk", "We listen to what the customer needs", BLUE),
             ("doc", "Plan", "We write the first version in one page", TEAL),
             ("flag", "Try", "The customer uses it, and says what is missing", NAVY)]
    for i, (k, h, t, c) in enumerate(steps):
        x = 40 + i * 513
        s.card(x, 170, 494, 520, W_, c)
        s.med(k, x + 247, 290, 62, c)
        s.t(x + 247, 430, h, 44, c, 700, "m", mw=440)
        s.p(x + 247, 500, t, 30, 414, a="m")
    s.foot("The customer decides what comes next. **Each step ends with a yes or a no.**", BLUE)
    return s


@figure("102_two_products", "Two products, one foundation")
def _():
    s = new("Two products, on one foundation", TEAL)
    s.card(40, 170, 750, 470, W_, BLUE)
    s.card(810, 170, 750, 470, W_, TEAL)
    s.med("phone", 200, 290, 56, BLUE)
    s.t(300, 290, "A SuperApp", 40, NAVY, 700)
    s.p(300, 340, "One app under the customer's own name, behind one sign-in.", 28, 470)
    s.med("box", 970, 290, 56, TEAL)
    s.t(1070, 290, "Cloud in the Box", 40, TEAL, 700)
    s.p(1070, 340, "A whole company in one box, with its own private cloud.", 28, 470)
    s.pill(440, 520, "From USD 50,000", BLUE, 28, w=420)
    s.pill(1210, 520, "A fee per person", TEAL, 28, w=420)
    s.foot("Take one. **The other can be added later.**", NAVY)
    return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    warnings = 0
    for name, title, draw in ALL:
        s = draw()
        found = s.lint()
        for w in found:
            print(f"{name}: {w}")
        warnings += len(found)
        s.save(os.path.join(OUT, f"{name}.svg"))
    print(f"{len(ALL)} figures, {warnings} warnings")
    sys.exit(1 if warnings else 0)
