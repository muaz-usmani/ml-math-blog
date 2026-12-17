# Plan: attention (the centerpiece of the transformer)

Status: draft plan, waiting for the user's review (2026-12-17).
A standalone post, order 6, right after the RNN cell (order 5). Not part of the
time series series.

## The one sentence

Attention lets each word rebuild itself as a blend of all the words in the
sentence: score how well it matches each word, turn the scores into shares that
add up to 1, and take the blend.

## The story

Goal: make the word "bank" mean the riverside in "the river bank" and the money
place in "the bank loan", using nothing but arithmetic on the words' numbers.

Path: a computer stores each word as a fixed list of numbers, so "bank" starts
out stuck halfway between water and money, in both sentences → the fix is to
let "bank" look at its neighbours and take some of their meaning → three steps
make that precise (score, share, blend) → do all three by hand and watch
"bank" move toward "river" in one sentence and toward "loan" in the other →
play with the neighbour and the sharpness → that's exactly the core of a
transformer, once each word gets three learned versions of itself (query, key,
value).

## What the reader must already know

- Nothing from earlier posts. The RNN cell post (order 5) is a useful contrast:
  an RNN passes one memory along the sentence step by step; attention lets every
  word look at every other word directly. One line plus a link; reading it is
  not required.
- Inline reminders (two lines each):
  - A word can be stored as a short list of numbers (a "meaning map"). Real
    models use hundreds of numbers; we use two so it can be drawn: how watery
    and how money-ish.
  - eˣ ("e to the power x", e ≈ 2.72): turns any number into a positive one,
    and makes bigger numbers count much more. e⁰ = 1, e² ≈ 7.39, e⁴ ≈ 54.6.

## Running example

Two three-word sentences that share the word "bank":

- "the river bank"
- "the bank loan"

Each word is two numbers, (watery, money-ish):

| word | numbers | why |
|---|---|---|
| the | (0, 0) | a filler word: no water, no money |
| river | (2, 0) | all water |
| loan | (0, 2) | all money |
| bank | (1, 1) | ambiguous: halfway between |

The question the whole post answers: how does "bank" end up near "river" in
one sentence and near "loan" in the other?

Simplification, stated in the post: in the main text each word uses its own
two numbers for everything (matching and blending). Real transformers first
turn each word into three different versions (query, key, value). Section 6
explains why, using a weakness the reader has already seen in the numbers.

## Visuals

| # | Shows | Why it helps | Static / interactive | Section |
|---|---|---|---|---|
| 1 | The meaning map: river, loan, the and bank as points on a (watery, money-ish) plane; bank sits in the middle, the same in both sentences | The problem in one picture: one fixed spot can't mean two things | static | The question |
| 2 | "Who listens to whom": bank with arrows to the, river and itself, arrow thickness = how much it listens | The idea before any numbers: look at everyone, listen more to some | static | The idea |
| 3 | Match score: three small panels, two arrows each: pointing the same way (big positive score), at right angles (zero), opposite (negative) | What "multiply matching numbers and add" measures | static | The math |
| 4 | From scores to shares: bars of bank's scores (0, 2, 2) → bars after eˣ (1, 7.39, 7.39) → shares (6%, 47%, 47%) | Why eˣ and dividing by the total gives shares that are positive and add to 1 | static | The math |
| 5 | Bank moves: the meaning map for both sentences side by side, with an arrow from bank's old spot (1, 1) to its new one: (1.40, 0.47) and (0.47, 1.40) | The payoff: same word, same rule, different meaning | static (numbers from code) | By hand |
| 6 | Attention playground: move the neighbour word (two sliders, or pick river / loan / the), and a "sharpness" slider that multiplies the scores; bars show the shares, the map shows where bank lands; a one-line note reacts | Neighbours pull bank toward them; sharpness 0 = plain average, high sharpness = copy the best match | interactive | See it |
| 7 | The attention grid: 3×3 table for "the river bank", each row = one word, shaded by how much it listens to each word (every word at once) | What "attention" in a transformer looks like, and why it runs on all words at the same time | static | Where this shows up |

Deviation from CLAUDE.md (same as the RNN post): diagrams 1, 2, 5 and 7 are drawn
with matplotlib in sketch mode instead of Excalidraw, so their numbers come
straight from the code.

## Worked example by hand

"the river bank", rebuilding "bank" = (1, 1).

Step 1, score (multiply matching numbers and add):

| bank looks at | numbers | score |
|---|---|---|
| the | (0, 0) | 1×0 + 1×0 = 0 |
| river | (2, 0) | 1×2 + 1×0 = 2 |
| bank | (1, 1) | 1×1 + 1×1 = 2 |

Step 2, shares: e⁰ = 1, e² ≈ 7.39, e² ≈ 7.39; total ≈ 15.78.
Shares: 1/15.78 ≈ 0.06, 7.39/15.78 ≈ 0.47, 0.47 (they add to 1).

Step 3, blend:
0.06 × (0, 0) + 0.47 × (2, 0) + 0.47 × (1, 1) ≈ (1.40, 0.47)

Bank moved from (1, 1) to (1.40, 0.47): more watery, less money-ish.
In "the bank loan" the same steps give (0.47, 1.40): it moves toward money.

(Exact values from code: shares 0.063, 0.468, 0.468; new bank (1.405, 0.468).
Rounding to two places in each step gives (1.41, 0.47); the post will say the
numbers are rounded and quote the code's values.)

Side result used in section 6: "river" gives 87% of its attention to itself
(scores 0, 4, 2), because with only its own numbers a word matches itself best.

## Left out on purpose

- How the dials (query, key, value) are learned: training.
- Multi-head attention: one line in section 6.
- Word order / positional encoding: one honest line (attention by itself
  doesn't know which word came first; transformers add that separately).
- Masking (words not looking ahead).
- The rest of the transformer block: feed-forward layer, residual connections,
  layer normalisation. One line saying they exist.
- Why divide by √d: one line in section 6 plus a collapsible callout (it's the
  same as the "sharpness" knob from the playground).
- How words get their numbers in the first place (embeddings): one line.

## Outline

| # | Section | What it adds toward the goal | Opens with (from the section before) | Leaves for the next | Status |
|---|---|---|---|---|---|
| 1 | One word, two meanings | The problem: "bank" in two sentences; a word stored as two numbers (meaning map, fig 1); a fixed spot can't mean both. One line contrasting with the RNN post | — | Could "bank" move depending on its neighbours? | not started |
| 2 | Look around, then blend | The idea: every word looks at all the words, listens more to the ones that match, becomes a blend (fig 2). Analogy: tuning in to the conversations at a party that are about what you care about; where it breaks (you never fully ignore anyone; you also listen to yourself) | How could bank take meaning from its neighbours? | How do we measure "matches" with numbers, and turn it into "how much to listen"? | not started |
| 3 | Score, share, blend | The three steps as math: match score (dot product, fig 3), shares via eˣ and dividing by the total (softmax, fig 4), weighted blend. One plain-words line after each equation | How do we measure a match with numbers? | Let's run it on bank | not started |
| 4 | Bank, by hand | The worked example above, as a table; fig 5 shows bank moving in both sentences | The three steps, ready to use | What if the neighbour changes, or the matching gets pickier? | not started |
| 5 | Move the neighbour | Interactive fig 6 plus "things to try" (put the neighbour at (0, 0); turn sharpness to 0; turn it up high; put the neighbour opposite bank) | What if the neighbour changes? | Where does this sit in a real transformer? | not started |
| 6 | Where this lives in a transformer | All words at once: the attention grid (fig 7), no passing along like an RNN. The weakness in our simple version (river listens 87% to itself) → why each word gets three learned versions: query (what I'm looking for), key (what I match on), value (what I hand over). The real formula softmax(QKᵀ/√d)V mapped onto score, share, blend. One line each: many heads, positions, the rest of the block. Callout: why √d | Where does this sit in a real transformer? | — | not started |
| 7 | Recap | 3–5 bullets | | | not started |

Target: about a 10-minute read. If section 6 gets long, queries/keys/values
could become their own post (to discuss with the user).
