# CLAUDE.md

**No Magic, Just Math**: a blog explaining the math behind machine learning, one idea per post, with hand-drawn pictures. See README.md for tools, layout and publishing.

## Who reads it

Curious people who know high-school algebra but not linear algebra or calculus notation. Write for them, not for ML engineers. Explain every term the first time it appears.

## Philosophy

1. **One idea per post.** Each post answers one question. If it needs another idea the reader may not know, give a two-line reminder or make that idea its own post; no detours.
2. **Intuition before notation.** Story or everyday situation → picture → plain words → math → example by hand → see it in action. Never a formula before the reader knows what it is for.
3. **Every key idea gets a picture.** A post isn't finished until each important idea has a visual, and each visual explains something; none are decoration.
4. **One running example.** One small, concrete situation carries the whole post, with numbers small enough to check with a pencil.
5. **Honest.** Every number in the text comes from the code that draws the figures. Analogies say where they break. No "it can be shown that…".
6. **Short beats complete.** Aim for about a 10-minute read. Optional depth (proofs, side notes) goes in collapsible callouts (`collapse="true"`). If a topic needs more than that, split it into two posts.

## Series in progress

- **Time series modeling:** roadmap, decisions and status in `posts/_series-time-series.md`. Read it before planning the next post in the series, and update its status table after each post is agreed or published.

## Workflow for a new post

1. The user gives a topic.
2. **Plan before writing any prose.** Copy `posts/_template/` to `posts/<topic-slug>/` and fill in `_plan.md` (the leading `_` keeps it off the site). The plan covers:
   - the one sentence the reader should remember
   - what the reader must already know (and which earlier post covers it)
   - the running example
   - every visual: what it shows, why it helps, static or interactive
   - the example worked by hand, with its actual numbers
   - what is deliberately left out
   - the section outline
3. **Stop and let the user review the plan.** Do not start the post until they agree.
4. Write the post, render it, look at every figure, and check every number in the text against the code's output.
5. The user reviews; publish only when they say so (steps in README.md). New posts start with `draft: true`.
6. Every post has an `order:` number in its front matter; the home page lists posts by it, in reading order. A new post takes the next number after the latest one.
7. Editing the text of a post that was already rendered: render that post on its own first (`quarto render posts/<slug>/index.qmd --no-execute-daemon`). With `freeze`, a whole-site render reuses the stored copy in `_freeze/`, old text included.

## How posts are written

- Follow the section order in `posts/_template/index.qmd`.
- Define every symbol right before its first use, in words.
- After each equation, one line saying in plain words what it just said.
- Work at least one example by hand with small numbers.

## Visuals

- All images should look hand-drawn.
- **Static by default.**
  - Plots: matplotlib wrapped in `figures.sketch.sketch()` (xkcd mode with the shared pen colours). Do not use default-style matplotlib.
  - Diagrams: Excalidraw, saved as `*.excalidraw.svg` inside the post's folder (editable and embeddable).
- **Interactive when the point is "turn this knob and see what happens":** at most one or two per post, using Quarto's built-in Observable JS (`{ojs}` cells), which runs in the reader's browser on the static site. The pattern (reference: the window slider in `posts/time-series-trend-seasonality/index.qmd`):
  - Pass data from Python with `ojs_define(name={...})`, using plain Python lists (not numpy). In OJS, `transpose(name)` turns it into rows.
  - Control: `viewof x = Inputs.range(...)`. Do not name an OJS variable `window` (reserved).
  - Chart: Observable Plot with the pen colours from `figures/sketch.py`, the font list `'Humor Sans', 'Comic Neue', 'Comic Sans MS', cursive`, axis lines as `Plot.ruleX`/`ruleY` with `strokeWidth: 2`, then pass it through the post's `sketchify()` cell (an SVG wobble filter) for the hand-drawn look.
  - Add a one-line OJS `md` note under the chart that reacts to the control.
  - Check it in a real browser: serve `_site/` locally and run `_scripts/shoot_interactive.py` at a few control values, then look at the screenshots.
- No animations for now.
- Images live next to the post that uses them; only shared images go in `assets/`.
