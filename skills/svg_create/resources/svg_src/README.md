# The pictures of this book

`figures.py` holds every picture of the book, one function each. `kit.py` is the drawing kit: copied from the skill
`svg_create` and not edited per book.

```sh
cd .svg_src
python3 figures.py     # must end with "0 warnings"; writes ../images/NNN_name.svg
```

- `../images/*.svg` is generated. Change `figures.py` and run again; never edit an SVG by hand.
- Name a picture `NNN_name`: `1xx` is chapter 1, `2xx` chapter 2, and so on. Link it from a page as
  `![a full sentence](../images/NNN_name.svg)`.
- The text of every picture is written in `figures.py`. A fact changes in the page and the picture together.
- `look.cjs` writes PNG sheets to look at (playwright needed; `SLIDES` and `PLAYWRIGHT` in its first line).
  `widths.cjs` measures the font again into `widths.json`.
- The full rules are in `/skill:svg_create`.
