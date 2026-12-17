# No Magic, Just Math

A blog that explains the math behind machine learning, one topic per post,
with hand-drawn pictures.

**Goals**

1. The reader actually understands the math, not just the vocabulary.
2. Every idea gets a picture, and the pictures look hand-drawn.

## Tools

| Need | Tool | Why |
|---|---|---|
| Writing + math | [Quarto](https://quarto.org) (`.qmd` files) | Markdown with LaTeX math built in, runs Python inline, builds a static site |
| Diagrams (boxes, arrows, intuition sketches) | [Excalidraw](https://excalidraw.com) + the **Excalidraw** VS Code extension (`pomdtr.excalidraw-editor`) | Hand-drawn look out of the box; a file named `*.excalidraw.svg` is both an image Quarto can show *and* a drawing you can reopen and edit in VS Code |
| Plots of functions and data | matplotlib in xkcd mode, via [`figures/sketch.py`](figures/sketch.py) | Real, accurate curves drawn with wobbly lines, so they match the diagrams |
| Screenshots | any; save into the post's folder (or [`assets/screenshots/`](assets/screenshots/) if shared) | |

## Layout

```
posts/
  _template/index.qmd     copy this to start a post (folders starting with _ are not published)
  <topic-slug>/
    index.qmd             the post
    *.excalidraw.svg      diagrams for this post
    *.png                 plots / screenshots for this post
figures/sketch.py         hand-drawn style for matplotlib
assets/screenshots/       images shared across posts
```

## One-time setup

1. Python environment: `python -m venv .venv`, then
   `.venv\Scripts\activate` and `pip install -r requirements.txt`.
2. Quarto lives inside the project, in `_tools/quarto/` (not committed;
   the `_` keeps Quarto from treating it as site content). To recreate it,
   download `quarto-<version>-win.zip` from
   https://github.com/quarto-dev/quarto-cli/releases, unzip it into
   `_tools/quarto/`, and add `.venv\Scripts\quarto.cmd` containing:
   ```
   @echo off
   "%~dp0..\..\_tools\quarto\bin\quarto.exe" %*
   ```
   With the venv active, `quarto` then works. (`pip install quarto-cli`
   fails on Windows: some of its paths are over 260 characters.)
3. Set `QUARTO_PYTHON` to `.venv\Scripts\python.exe` so posts run with the
   project's Python. VS Code terminals in this folder already do this
   (see `.vscode/settings.json`).
4. In VS Code, install the extensions **Quarto** (`quarto.quarto`) and
   **Excalidraw** (`pomdtr.excalidraw-editor`).

### macOS

1. Python environment (tested with Python 3.11):
   `python3 -m venv .venv`, then `source .venv/bin/activate` and
   `pip install -r requirements.txt`.
2. Quarto, inside the project as on Windows: download
   `quarto-<version>-macos.tar.gz` from
   https://github.com/quarto-dev/quarto-cli/releases, unpack it into
   `_tools/quarto/` (`mkdir -p _tools/quarto && tar -xzf quarto-*-macos.tar.gz -C _tools/quarto`),
   then link it into the venv:
   `ln -s ../../_tools/quarto/bin/quarto .venv/bin/quarto`.
   With the venv active, `quarto` then works. (`brew install --cask quarto`
   also works, but it asks for an admin password.)
3. Set `QUARTO_PYTHON`: `export QUARTO_PYTHON=$PWD/.venv/bin/python`.
   VS Code terminals in this folder already do this and put `.venv/bin` on
   the PATH (see `.vscode/settings.json`).
4. In VS Code, choose `.venv/bin/python` as the Python interpreter (the
   shared settings point to the Windows path), and install the two
   extensions above.
5. Fonts: the plots use Comic Sans MS, which comes with macOS. Don't install
   Humor Sans or Comic Neue: matplotlib tries them first, so the lettering
   in your new figures would differ from the published ones.

## Writing a post

1. Copy `posts/_template` to `posts/<topic-slug>`.
2. Draw diagrams: create `posts/<topic-slug>/name.excalidraw.svg` in VS Code;
   it opens in the Excalidraw editor. Reference it in the post like any image.
3. Preview with live reload:
   `quarto preview posts/<topic-slug>/index.qmd --port 4848 --no-browser --no-execute-daemon -M draft-mode:visible`,
   then open http://localhost:4848/posts/<topic-slug>/. The page reloads on every save.
   (Without `-M draft-mode:visible`, a post still marked `draft: true` previews as a blank page.)
4. Set `order:` in the front matter to the next number after the latest post
   (the home page lists posts by it, in reading order).
5. Remove `draft: true` when it's ready, then `quarto render`; the site is in `_site/`.

**Editing a post that's already published:** render that post on its own first,
`quarto render posts/<topic-slug>/index.qmd`. Posts are frozen (`_freeze/`), so a
whole-site render reuses the stored copy and your text changes won't show up.

## Publishing

The site is published with GitHub Pages at
https://muaz-usmani.github.io/ml-math-blog/, served from the `gh-pages` branch
(Settings → Pages → Deploy from a branch → `gh-pages`, `/ (root)`).

To publish changes, commit them, then run:

```
quarto render --no-execute-daemon
quarto publish gh-pages --no-render --no-browser
```

This pushes the built `_site/` to `gh-pages`; never edit that branch by hand.
The site updates a few minutes later. (`--no-execute-daemon` avoids a
connection error with Quarto's background Python kernel on this machine.)
