# CLAUDE.md

Blog explaining the math behind machine learning, one topic per post. See README.md for tools and layout.

## Who reads it

Curious people who know high-school algebra but not linear algebra or calculus notation. Write for them, not for ML engineers.

## How posts are written

- Picture and plain words first, symbols second. Never introduce a formula before the reader knows what it is for.
- Define every symbol right before its first use, in words.
- After each equation, one line saying in plain words what it just said.
- Work at least one example by hand with small numbers.
- Follow the section order in `posts/_template/index.qmd`.

## Visuals

- All images should look hand-drawn.
- Diagrams: Excalidraw, saved as `*.excalidraw.svg` inside the post's folder (editable and embeddable).
- Plots: matplotlib wrapped in `figures.sketch.sketch()` (xkcd mode with the shared pen colours). Do not use default-style matplotlib.
- Images live next to the post that uses them; only shared images go in `assets/`.
