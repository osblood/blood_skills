# Design rules for a picture in a book

Carried over from the `svg_create` skill of hero_skills (its theme and brief rules), rewritten for the script
model: the values are the kit's (1600 × 900) and the words live in `figures.py`.

## The three rules

1. **The content wins.** Every word and number comes from the page that shows the picture. An old picture or a
   sketch gives the layout, never the facts. When the page and the picture disagree, the page wins.
2. **Look like the reference.** When rebuilding a figure: the same title, layout, kind of diagram and place. Next to the
   original it must be recognisably the same figure.
3. **Dense, not airy.** Big type, panels that fill the canvas, no empty bands. "Too much space" is the most common
   complaint: fix it in the script (sizes and positions), not by adding words.

## Sizes on the canvas

| Role | Size | Notes |
|---|---|---|
| Title | 44–52 | `new(title)` uses 48; `mw=1480` |
| Subtitle, card heading | 30–40 | weight 700 |
| Bullet, body | 26–30 | `p()` with a width of the card minus 60 |
| Label, tile caption | 24 | the smallest size; a caption of 20 only in a tight corner |
| Footer | 28 | the banner at the bottom, `foot()` |

Margins 40 from the edge; gaps between cards 24–32; panels stretch to the full row height. The footer sits at y = 800.

## A line budget

SVG never wraps a line for you, so count characters before you write: a title about 40–50 characters on one line,
a bullet up to 70, a card label up to 20, a callout up to 40. `p()` wraps a text to a width, `lint()` warns when a
line is too wide for its `mw`. Shorten the text before you shrink it.

## Layouts

Choose one per picture and name it in the script:

- **Slide**: a title, a subtitle, a left column of bullets, a right card with the diagram, a callout under the card.
- **Panels**: no slide title. One to three panels side by side or stacked, titles inside each panel, the content spread
  over the full width, an optional legend and banner.
- **Cover**: a title and a subtitle, a single large icon or diagram, one line of the book.
- **Cards**: a row of two to five cards with the same structure (icon, heading, two or three lines), like `101_three_steps`.

A fixed grammar is too narrow: a comparison needs two columns, a process needs arrows, a timeline needs an axis.

## Components

Build from the kit rather than from loose shapes: an icon in a disc (`med`), an item (icon + heading + text), a pill for a
price or a number, a footer, a phone for an app, a container for a server or a box, a number badge (`num`). A named
component is drawn more evenly than a vague description.

## Colour by role

- Accents: `BLUE` for the answer or the product, `TEAL` for the second product or the done state, `NAVY` for the
  foundation or the decision, `RED` for the problem or the risk, `AMB` for the custom or the open question.
- Text: `INK` titles, `BODY` text, `MUT` captions. Cards are white (`W_`) on the ground (`GROUND`) with a `LINE` border.
- One colour means one thing in the whole book: keep the same role for the same accent in every picture.

## Review before you ship

- Ground colour and type sizes as above; nothing under 24.
- No text past a card edge, the canvas, or another text (`lint()` says so).
- Density: no empty band taller than about 80 px, no cluster in one corner.
- Every word and number matches the page that shows the picture.
- The picture reads in one order, from the title down, left to right.
