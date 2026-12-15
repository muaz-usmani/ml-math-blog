# Plan: Taking a time series apart (trend and seasonality)

Series: **Time series modeling**, step 1 of 9 ("Time series basics").
Status: **proposed, waiting for review.** Nothing is written until this is agreed.

## Decision first: split step 1 into three posts

Step 1 names five ideas (trend, seasonality, stationarity, autocorrelation, time-respecting
splits). Covering them all in one post would break "one idea per post" and the
10-minute read. Proposed split:

| Post | Question it answers | Ideas |
|---|---|---|
| **1a (this plan)** | What is a time series made of? | trend, seasonality, leftover |
| 1b | Does yesterday predict today? | autocorrelation, stationarity |
| 1c | How do you test a forecast honestly? | train/test splits that respect time |

They build on each other: 1b uses the leftover from 1a, and 1c sets up the "beat the
baseline" scoring that step 2 needs.

## Series-wide running example (proposed)

A small café's **daily coffee sales**, made up with code (like the plants), so we
know the true trend and pattern and can check our methods against them. One shared
generator (e.g. `figures/cafe.py`) gives every post in the series the same data:
about two years of daily sales with growth that slows over time, a weekly rhythm
(weekends busy), a yearly rhythm (used from post 1b or step 2 on), and noise.
Later steps (neural nets) may add a real dataset as a second example. We decide that when we get there.

## The one sentence

A time series is usually a slow drift (**trend**) plus a rhythm that repeats on the
calendar (**seasonality**) plus leftover noise, and pulling these three apart is the
first thing you do before forecasting anything.

## What the reader must already know

- What an average is. Nothing else.
- Optional link back to the bias-variance post: there the order of the plants didn't
  matter, but here the order *is* the information.

## Running example in this post

The café's first 12 weeks of daily sales. The café is newly opened, so sales are
climbing, and weekends are busier than weekdays. The first two weeks are the hand-worked example below.

## Visuals

| # | Shows | Why it helps | Static / interactive | Section |
|---|---|---|---|---|
| 1 | 12 weeks of daily sales as one wiggly line | The situation: "what's going on in here?" | static | The question |
| 2 | The same 84 days in order vs. shuffled | Order carries the information. Shuffled, the pattern vanishes. This is what makes time series different from the plants | static | The idea |
| 3 | The sales split into stacked panels: sales = trend + weekly pattern + leftover | The core picture of the post, shown before any math | static | The idea |
| 4 | **Moving-average window slider** (1–14 days) drawn over the sales | Turn the knob: a 7- or 14-day window wipes out the weekly wiggle, while 5 or 10 days don't. Shows *why* the window must match the rhythm | **interactive** (first one on the blog). Static fallback if it doesn't work out: three small panels for windows 3, 7, 10 | See it |
| 5 | Bars: estimated effect of each weekday, with the true values marked | Checks that the method recovers what we built in | static | See it |

## Worked example by hand

The café's first two weeks (day 1 is a Monday):

| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weekday | Mon | Tue | Wed | Thu | Fri | Sat | Sun | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
| Cups sold | 91 | 92 | 97 | 103 | 107 | 117 | 114 | 96 | 101 | 104 | 106 | 118 | 124 | 121 |

(Built as trend 100, 101, …, 113 + weekly pattern Mon −10, Tue −8, Wed −5, Thu −2,
Fri +5, Sat +12, Sun +8 + small noise. Checked with code.)

1. **Trend on day 4** = average of days 1–7 = 721 / 7 = **103**. A full week contains
   each weekday once, so the busy and quiet days cancel out.
2. **Trend on day 6** = average of days 3–9 = 735 / 7 = **105**. **Trend on day 11** =
   average of days 8–14 = 770 / 7 = **110**.
3. **Thursday effect**: day 4 is 103 − 103 = 0 above trend; day 11 is 106 − 110 = −4.
   Average: **−2**. "Thursdays sell about 2 cups below the trend" (true value: −2).
4. **Saturday effect**: day 6 is 117 − 105 = **+12** (true value: +12).
5. **Leftover on day 11**: 106 − 110 − (−2) = **−2**. Just luck.

The other trend values (days 5, 7–10) come out within one cup of the truth. They go in a
table for the reader to check, not all worked by hand.

## Math (symbols introduced in this order)

- $t$: day number. $y_t$: cups sold on day $t$ (subscript explained in words).
- $y_t = T_t + S_t + R_t$, meaning sales = trend + seasonal effect + leftover.
- Trend estimate: $T_t \approx (y_{t-3} + y_{t-2} + \dots + y_{t+3}) / 7$, a centred
  7-day moving average.
- Seasonal effect for one weekday: the average of $y_t - T_t$ over all days that are that weekday.
- Leftover: $R_t = y_t - T_t - S_t$.

## Where this shows up in ML

- Day-of-week and month features: the most common inputs in real forecasting models.
- Libraries: classical decomposition and STL in `statsmodels`; Prophet models trend +
  seasonality directly.
- The "seasonal naive" forecast (same day last week) is the first baseline in step 2.
- Modern models build this step in: DLinear and Autoformer split the series with a moving
  average, and N-BEATS has trend and seasonality blocks. This sets up step 7's "why simple
  models sometimes win".

## Left out on purpose

- Autocorrelation and stationarity (post 1b), honest train/test splits (post 1c),
  forecasting itself (step 2).
- Multiplicative seasonality (swings that grow as sales grow): one sentence at most.
- Several rhythms at once (weekly *and* yearly), holidays and special events.
- The fiddly centring needed when the rhythm has an even length (e.g. 12 months), STL's internals.
- Making the seven weekday effects add up to exactly zero: a collapsible note at most.

## Outline

1. **The question:** a new café, 12 weeks of sales (visual 1). How do we make sense of this before predicting tomorrow?
2. **The idea, without symbols:** order matters (visual 2). Three ingredients: drift, rhythm, luck (visual 3). Analogy: a tide (slow rise) with waves (rhythm) and splashes (luck). Callout with the one sentence.
3. **Now the math:** $y_t = T_t + S_t + R_t$, then the moving average, weekday effects and leftover, each followed by one plain-words line.
4. **Work one example by hand:** the two weeks above.
5. **See it:** window slider (visual 4), weekday bars vs. truth (visual 5).
6. **Where this shows up in ML:** as above, plus a pointer to post 1b.
7. **Recap:** 3–4 bullets.

Target: about a 10-minute read.
