# Plan: the RNN cell

Agreed with the user on 2026-12-16 ("go with the suggestions"). A standalone post,
not part of the time series series (which is on hold; its step 5 can build on this).
Target: under 5 minutes of reading, with most of the understanding coming from two
rich interactives.

## The one sentence

An RNN cell is one small rule used over and over: new memory = squash(dial × old
memory + dial × new input). It uses the same dials at every step.

## What the reader must already know

- Nothing from earlier posts.
- Two inline reminders: a "weight" is a dial that multiplies a number; tanh is a
  squash that keeps any number between −1 and +1.
- The memory is ONE number (no vectors, no matrices), so everything can be checked
  with a pencil.

## Running example

A friend tells you about their week, one day at a time: great day (+1), nothing (0),
nothing (0), bad day (−1), nothing (0). The cell reads `+1, 0, 0, −1, 0` and keeps
one number: its running sense of how the week is going.

## Visuals

| # | Shows | Why it helps | Static / interactive | Section |
|---|---|---|---|---|
| 1 | The cell: one box, input in, memory out, memory loops back in | The whole idea in one picture, before any symbols | static (matplotlib sketch) | The question |
| 2 | "One step" calculator: sliders for old memory, input, w, u; the arithmetic written out live, a dot on the tanh curve | What a single step does, and why the squash keeps memory in −1..+1 | interactive | Now the math |
| 3 | Unrolled: the same box 5 times in a row, with the hand-worked numbers on the arrows | Same cell, same dials, not 5 different cells | static (matplotlib sketch, numbers from code) | Work one example by hand |
| 4 | Sequence playground: click the 10 inputs (0 → +1 → −1), sliders w and u, squash on/off; memory line with values; a note that reacts | Memory length depends on w; negative w flips; w > 1 without the squash explodes, with it the cell gets stuck | interactive | See it |

Deviation from CLAUDE.md: diagrams 1 and 3 are drawn with matplotlib in sketch mode
instead of Excalidraw, so the numbers in diagram 3 come straight from the code.

## Worked example by hand

w = 0.5, u = 1, b = 0, starting memory 0.

| step | input | 0.5 × old memory + input | memory after the squash |
|---|---|---|---|
| 1 | +1 | 0 + 1 = 1.00 | 0.76 |
| 2 | 0 | 0.38 | 0.36 |
| 3 | 0 | 0.18 | 0.18 |
| 4 | −1 | 0.09 − 1 = −0.91 | −0.72 |
| 5 | 0 | −0.36 | −0.35 |

## Left out on purpose

- Training (backpropagation through time) and how the dials are learned.
- The output layer.
- LSTM and GRU (one line in "Where this shows up").
- The math of vanishing gradients (the playground only shows memory fading).
- Many memory numbers at once: only in a collapsible callout.

## Outline

1. The question: the friend's week, the cell picture.
2. The idea, without symbols: carry one number; fold in each new day; squash.
3. Now the math: the rule, symbols, tanh; interactive 1.
4. Work one example by hand: table + unrolled picture.
5. See it: interactive 2, plus "things to try".
6. Where this shows up in ML: PyTorch `nn.RNN`, why LSTM/GRU exist; callouts
   "many numbers at once" and "seen this before?" (café noise in post 1b).
7. Recap.
