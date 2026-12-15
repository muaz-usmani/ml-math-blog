"""Hand-drawn style for matplotlib plots.

Use for anything that is a real plot of a function or data (a loss curve, a
sigmoid, points and a fitted line). For boxes-and-arrows diagrams, use
Excalidraw instead (see README).

    from figures.sketch import sketch, save

    with sketch():
        fig, ax = plt.subplots()
        ax.plot(x, y)
        save(fig, "posts/my-post/loss-curve.png")
"""

from contextlib import contextmanager
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager

# Muted "marker pen" colours, roughly matching Excalidraw's defaults so plots
# and diagrams look like they came from the same notebook.
PENS = ["#1e1e1e", "#e03131", "#1971c2", "#2f9e44", "#f08c00", "#9c36b5"]


@contextmanager
def sketch(scale: float = 1.0, length: float = 100, randomness: float = 2):
    """Draw everything inside this block with wobbly, hand-drawn lines."""
    with plt.xkcd(scale=scale, length=length, randomness=randomness):
        # xkcd mode lists several handwriting fonts; keep only the installed
        # ones, otherwise matplotlib prints a "findfont" warning per missing font.
        installed = {f.name for f in font_manager.fontManager.ttflist}
        hand = [f for f in plt.rcParams["font.family"] if f in installed]
        plt.rcParams["font.family"] = hand or ["sans-serif"]
        plt.rcParams["axes.prop_cycle"] = plt.cycler(color=PENS)
        plt.rcParams["figure.facecolor"] = "white"
        plt.rcParams["axes.spines.top"] = False
        plt.rcParams["axes.spines.right"] = False
        yield


def save(fig, path: str | Path, dpi: int = 200) -> Path:
    """Save a figure as PNG next to the post that uses it."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    return path
