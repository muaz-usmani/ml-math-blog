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

## Series

- **Attention, and how it spread to other kinds of data** (images, sound, music, mixing them): roadmap in `posts/_series-attention.md` (draft, 2026-12-17). Read it before planning any post in the series, and update its status table after each post is agreed or published.
- **Time series modeling: on hold** (user's decision, 2026-12-17). Roadmap, decisions and status are in `posts/_series-time-series.md`. Do not plan or suggest the next post in the series until the user resumes it; when they do, read that file first and update its status table after each post is agreed or published.

## Workflow for a new post

1. The user gives a topic.
2. **Plan before writing any prose.** Copy `posts/_template/` to `posts/<topic-slug>/` and fill in `_plan.md` (the leading `_` keeps it off the site). The plan covers:
   - the one sentence the reader should remember
   - the story: the one goal the whole post works toward, and how the reader gets there
   - what the reader must already know (and which earlier post covers it)
   - the running example
   - every visual: what it shows, why it helps, static or interactive
   - the example worked by hand, with its actual numbers
   - what is deliberately left out
   - the section outline: for each section, what it adds toward the goal, the question it opens with (picked up from the section before) and the question it leaves for the next
3. **Stop and let the user review the plan.** Do not start the post until they agree.
4. **Write one section at a time. Never write the whole post, or more than one section, in one go.** For each section:
   1. Write only that section into `index.qmd` (it holds the approved sections plus this one; nothing for later sections, no placeholders).
   2. Make sure the local preview is running (see "Local preview" below), look at the section's figures, and check every number in it against the code's output.
   3. Give the user the clickable link to the section (`http://localhost:4848/posts/<slug>/#<section-id>`), then **stop and wait**. The user reads it and either approves it or asks for changes.
   4. Revise until the user approves. Only after an explicit approval, start the next section.
   5. Mark the section approved in `_plan.md`, so a later session knows where the post stands.
5. **It must read as one blog post, not as separate pieces.** Every section serves the one goal from the plan and moves the same running example forward. A section opens from where the one before left the reader and ends by raising the question the next one answers. Headings are in the post's own words, not the template's labels. When the last section is approved, read the whole post top to bottom for flow and show the user any linking edits it needs before making them.
6. The user reviews the whole post; publish only when they say so (steps in README.md). New posts start with `draft: true`.
7. Every post has an `order:` number in its front matter; the home page lists posts by it, in reading order. A new post takes the next number after the latest one.
8. Editing the text of a post that was already rendered: render that post on its own first (`quarto render posts/<slug>/index.qmd --no-execute-daemon`). With `freeze`, a whole-site render reuses the stored copy in `_freeze/`, old text included.

## Local preview

While a post is being written, keep a live preview running so the user can just click a link. Start it in the background (with `QUARTO_PYTHON` set to `.venv/Scripts/python.exe` and `.venv/Scripts` on the PATH) when work on a post begins, and stop it when the post is done:

```
quarto preview posts/<slug>/index.qmd --port 4848 --no-browser --no-execute-daemon -M draft-mode:visible
```

It re-renders and reloads the page on every save, so the same link stays valid: `http://localhost:4848/posts/<slug>/`. Port 4848 always, so the link never changes. If the server is not answering, restart it before giving the user a link. `-M draft-mode:visible` is needed because new posts are drafts. Local preview is for iterating; the public site on GitHub Pages changes only when the user says publish.

## Syncing work between machines

The user works on more than one machine (Windows and macOS) and must be able to stop a post on one and continue on the other. So work in progress lives on GitHub's `main` branch, not just on one disk:

- **At the start of a session, `git pull` on `main`** before touching a post. Then read the post's `_plan.md` to see which sections are approved.
- **Commit and push to `origin main` after every step that changes a post:** the plan, each new section, each revision, each approval (with its status in `_plan.md`). Include the post's `_freeze/` files. The user has given standing permission for these pushes; no need to ask each time.
- Pushing `main` is safe for drafts: the public site is served from the `gh-pages` branch, which only `quarto publish` changes (no GitHub Actions run on `main`), and new posts carry `draft: true`. Publishing stays a separate step, done only when the user says so.
- On macOS, the preview command is the same, with `QUARTO_PYTHON` set to `.venv/bin/python` (see README.md, "macOS").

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
