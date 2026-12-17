# Plan: queries, keys and values

Status: plan agreed with the user on 2026-12-17. Writing section by section.
Post 2 of the attention series (roadmap: `posts/_series-attention.md`), order 7.
Builds directly on post 1, `posts/attention/` (score, share, blend).

## The one sentence

Each word makes three versions of itself with three learned recipes: a
**query** (what I'm looking for), a **key** (what I can be found by) and a
**value** (what I hand over), so a word can listen to the words that are
*useful* to it, not just the words that are *like* it.

## The story

Goal: make "it" in "the cat ate because it was hungry" find "cat", which plain
attention from post 1 can't do.

Path: with post 1's attention, "it" listens 96% to itself, because a word's own
numbers always match itself best, and "it" and "cat" have nothing in common →
the fix is to stop using one set of numbers for three different jobs → give each
word a question, a label and a gift, made by three recipes → do it by hand: the
same three steps as post 1, but "it" now gives 96% of its attention to "cat" →
add the real formula's one extra tweak (÷√d) → turn the query's dials yourself →
the formula softmax(QKᵀ/√d)V in the papers is exactly this, plus many heads in
parallel.

## What the reader must already know

- Post 1, attention: score (multiply matching numbers and add), share
  (eˢᶜᵒʳᵉ, divide by the total), blend. A two-line reminder at the top, plus a
  link.
- Nothing else. The recipes are written as plain sums with four dials each
  ("new first number = a × first + b × second"), not as matrices; the matrix
  form appears only once, in section 6, decoded symbol by symbol.

## Running example

"The cat ate because it was hungry", cut down to the three words that matter:
**cat, ate, it**. Each word is two numbers, (animal-ness, pronoun-ness), on a
new meaning map:

| word | numbers | why |
|---|---|---|
| cat | (2, 0) | an animal, not a pronoun |
| ate | (0, 0) | neither (plays the role "the" played in post 1) |
| it | (0, 2) | a pronoun, nothing else |

Simplification, stated in the post: we keep only three words, so "the",
"because", "was" and "hungry" are left out. The recipes are chosen by us to make
the point (a real model learns them), and only the query recipe does anything
unusual; the key and value recipes hand over the word's own numbers. The post
says so, and says why a real model also learns keys and values that differ.

The three recipes:

- **Query:** (pronoun-ness, 0). In words: "the more of a pronoun I am, the
  harder I look for animals." Dials: first = 0 × animal + 1 × pronoun;
  second = 0 × animal + 0 × pronoun.
- **Key:** the word's own numbers. "My label says what I am."
- **Value:** the word's own numbers. "I hand over what I am."

## Visuals

| # | Shows | Why it helps | Static / interactive | Section |
|---|---|---|---|---|
| 1 | The new meaning map (cat, ate, it), next to "it"'s row from post 1's attention: 2%, 2%, 96% to itself | The problem in one picture: "it" and "cat" sit at right angles (score 0), so plain attention can't connect them | static | The question |
| 2 | One word, three cards: "it" turned into a query ("looking for: an animal"), a key ("I am: a pronoun") and a value ("I hand over: pronoun-ness"); same for "cat" | The idea before any numbers: three versions, three jobs | static | The idea |
| 3 | Queries and keys on the map: "it"'s query arrow now points the same way as "cat"'s key; the shadow picture from post 1 shows the score 4 | Why the new score is big: the match is now between a question and a label, not between two words | static | The math |
| 4 | Before / after: "it"'s shares with plain attention (2%, 2%, 96%) vs with queries and keys (96%, 2%, 2%), and where "it" lands on the map each time | The payoff: same three steps, new recipes, "it" now takes on "cat"'s meaning | static (numbers from code) | By hand |
| 5 | Query playground: two sliders for "it"'s query dials (how hard it looks for animals, how hard for pronouns), plus a "÷√d" on/off switch; arrows for the query and keys, bars for the shares, where "it" lands, a note that reacts | Turning the query decides whom a word listens to; ÷√d softens the shares | interactive | See it |
| 6 | The full grid for cat, ate, it with queries and keys (rows: cat 33/33/33, ate 33/33/33, it 89/5/5), labelled with the formula's symbols | Connects the hand example to softmax(QKᵀ/√d)V | static | Where this shows up |

All drawn with matplotlib in sketch mode (same deviation from CLAUDE.md as post 1),
except the interactive (OJS).

## Worked example by hand

Rebuild "it" = (0, 2).

Plain attention (post 1), as the reminder:
scores with cat, ate, it = 0, 0, 4 → e: 1, 1, 54.6 → shares 0.02, 0.02, 0.96 →
new it ≈ (0.04, 1.93). It stays a pronoun.

With queries, keys and values:

| | cat | ate | it |
|---|---|---|---|
| query | (0, 0) | (0, 0) | (2, 0) |
| key | (2, 0) | (0, 0) | (0, 2) |
| value | (2, 0) | (0, 0) | (0, 2) |

"it"'s query (2, 0) against each key:
- cat: 2×2 + 0×0 = **4**
- ate: 2×0 + 0×0 = **0**
- it: 2×0 + 0×2 = **0**

e: 54.6, 1, 1; total 56.6 → shares 0.96, 0.02, 0.02 → blend of values:
0.96 × (2, 0) + 0.02 × (0, 0) + 0.02 × (0, 2) ≈ (1.93, 0.04).
"it" now carries the meaning "cat". The exact mirror image of the plain version.

Then the real tweak: divide each score by √2 ≈ 1.41 (two numbers per word):
4 → 2.83 → e: 16.92, 1, 1; total 18.92 → shares 0.89, 0.05, 0.05 →
new it ≈ (1.79, 0.11). Still mostly "cat", a little less sure.

(From code: unscaled shares 0.9647, 0.0177, 0.0177, new it (1.9293, 0.0353);
scaled shares 0.8943, 0.0529, 0.0529, new it (1.7886, 0.1057).)

Side result for section 6: "cat" and "ate" have empty queries (0, 0), so all
their scores are 0 and they listen to everyone equally (33% each). Honest note:
in a real model every word has a non-empty query.

## Left out on purpose

- How the recipes are learned (training, gradients): one line ("they start as
  random numbers and are nudged, over lots of text, toward whatever helps").
- Matrices and matrix multiplication beyond decoding the one formula in
  section 6.
- What the many heads are combined with afterwards (the output recipe): one line.
- Word order / positions: post 3. One line at the end.
- Masking: already mentioned in post 1.
- Cross-attention (queries from one source, keys and values from another): one
  teaser line, since it's step 6 of the series.

## Outline

| # | Section | What it adds toward the goal | Opens with (from the section before) | Leaves for the next | Status |
|---|---|---|---|---|---|
| 1 | A word that needs a stranger | Reminder of post 1 in two lines; the sentence; the cat/ate/it map; plain attention gives "it" 96% to itself (fig 1) | — | How can "it" find a word it has nothing in common with? | approved 2026-12-17 |
| 2 | A question, a label and a gift | The idea: three versions per word, one per job (fig 2). Analogy: searching a library: what you type (query), the tags on each book (key), the book you take home (value); where it breaks (you take home a blend of every book, weighted; nobody writes the tags, they're learned) | How can "it" find "cat"? | How do you make three versions out of one word's two numbers? | approved 2026-12-17 |
| 3 | Three recipes | The recipe (four dials, two sums); query, key, value recipes; score = query · key; share and blend as in post 1 but with values; the ÷√d tweak (callout: why √d and not d). Fig 3 | How do you make three versions? | Let's run it on "it" | not started |
| 4 | "it", by hand | The table above, the mirror image of post 1's result, then the ÷√2 version; fig 4 | The recipes, ready to use | What if the query's dials were different? | not started |
| 5 | Turn the query | Interactive fig 5 plus "things to try" (query (0, 2): back to post 1's self-listening; query (1, 1): split; switch ÷√d off and on) | What if the dials were different? | Is this what real transformers write down? | not started |
| 6 | The formula in the papers | softmax(QKᵀ/√d)V decoded symbol by symbol onto score, share, blend; fig 6. Recipes are learned. Many heads: several sets of recipes side by side, each free to look for something different (8 in the original transformer). Teaser: cross-attention later in the series. Order still missing → post 3 | Is this what transformers write down? | — | not started |
| 7 | Recap | 3–5 bullets | | | not started |

Target: about a 10-minute read.
