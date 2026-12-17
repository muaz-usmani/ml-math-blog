# Series roadmap: attention, and how it spread to every kind of data

The single source of truth for this series. Read it before planning the next
post, and update the status table after each post is agreed or published.
The leading `_` keeps this file off the website.

**Status of this roadmap: draft proposal (2026-12-17), waiting for the user's review.**

## Goal

Learn attention, the centerpiece of the transformer, then follow it out of
language: into images, into sound and music, and finally into models that mix
several kinds of data at once. One post at a time: plan → user agrees → write
section by section → publish → next. Keep the whole arc in mind, so each post
sets up the later ones.

## The thread that ties it together

Attention doesn't care what its inputs are. It only needs a row of pieces
("tokens"), each stored as a short list of numbers. Words are one kind of piece.
A patch of a picture is another, and so are a note in a melody or a slice of
sound. Every post after the first answers the same question for a new kind of
data: **what are the pieces, and what does attention find between them?**

Payoff planned for the multimodal post: the word "bank" from post 1 settles its
meaning by looking at a *picture* of a river, which closes the loop on the
series' first example.

## The steps

1. **Attention: score, share, blend.** A word rebuilds itself as a blend of
   the words around it ("bank" in "the river bank" vs "the bank loan").
   Plan: `posts/attention/_plan.md`.
2. **Queries, keys and values.** Why each word needs three versions of itself:
   what it is looking for, what it matches on, what it hands over. Needed later
   for cross-attention, where the three come from different kinds of data.
3. **Order.** Attention by itself can't tell "dog bites man" from "man bites
   dog". How transformers add position. Needed before images and music,
   where *where* a piece sits matters.
4. **Images: a picture as a sentence of patches** (Vision Transformer). Cut
   the image into squares; each square is a "word"; attention links distant
   parts of the picture.
5. **Sound and music.** A melody as a row of notes; attention finds the
   repeated phrase from bars earlier (Music Transformer). Sound as slices of a
   spectrogram (Whisper). Possibly two posts; decide when the step comes up.
6. **Time series.** See "Overlap with the time series series" below.
7. **Mixing kinds of data, part 1: cross-attention.** The queries come from
   one kind of data and the keys and values from another: text looking at an
   image (captioning, text-to-image), text looking at sound (Whisper's decoder).
8. **Mixing kinds of data, part 2: one shared meaning map.** Put pictures and
   sentences on the same map (CLIP), then feed image patches to a language
   model as if they were words.

A step becomes more than one post when it holds more than one idea (see
"One idea per post" in CLAUDE.md). Decide each split when the step comes up.

## Overlap with the time series series

Step 7 of `posts/_series-time-series.md` is "Transformers for time series"
(Informer, PatchTST, why simple linear models sometimes win). That series is
on hold. To avoid writing the same post twice, the user picks one of these:

- (a) Leave time series out of this series; the time series series covers it
  later and links back here.
- (b) Write it here as step 6; the time series series then links to it
  instead of repeating it.

## Decisions so far

- Posts in this series use `categories: [attention]` and take the next
  `order:` numbers after the RNN cell post (order 5).
- Each post has its own small running example, made of pieces few enough to
  check with a pencil (three words, four image patches, a few notes).

## Status

| Post | Topic | Folder | Status |
|---|---|---|---|
| 1 | Attention: score, share, blend | `posts/attention/` | plan drafted, waiting for review |
| 2 | Queries, keys and values | | |
| 3 | Order | | |
| 4 | Images | | |
| 5 | Sound and music | | |
| 6 | Time series | | depends on the overlap decision |
| 7 | Cross-attention | | |
| 8 | One shared meaning map | | |
