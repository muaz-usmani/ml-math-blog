# Plan: Does yesterday predict today? (autocorrelation and stationarity)

Series: **Time series modeling**, post 1b (step 1, "Time series basics"). See
`posts/_series-time-series.md`.
Status: **proposed, waiting for review.** Nothing is written until this is agreed.

## The one sentence

**Autocorrelation** measures how much a series echoes its own past (today following
yesterday), but it only means something when the series is **stationary**: its
average, its spread and its echoes stay the same whenever you look. A trend fakes
a strong echo.

## What the reader must already know

- Post 1a: trend, weekly rhythm, leftover, moving average.
- An average. Correlation is explained from scratch here.

## Running example

The café's full two years (730 days). The owner's question: *after an unusually
slow day, should I expect tomorrow to be slow too?* The answer is in the
**leftover** (sales minus trend minus weekday effect): whether one day's luck carries over to the next.

## A change from post 1a, explained in the post

1a found the trend with a **7-day** window. That's fine for seeing the rhythm, but
too short here: a three-day rainy spell gets swallowed into the "trend", which
wipes out the very streaks we want to measure. Measured on the café data:

| Trend window | Leftover echo at 1 / 2 / 3 days apart |
|---|---|
| 7 days | 0.12 / −0.32 / −0.37 (streaks destroyed, fake negative echoes) |
| 49 days (7 weeks) | 0.49 / 0.21 / 0.08, but a fake echo of about −0.17 at 17–20 days |
| **91 days (13 weeks)** | **0.50 / 0.22 / 0.11**, and about 0 at long gaps, matching the truth |
| True luck built into the data | 0.51 / 0.25 / 0.14 |

So 1b uses a **13-week** window. (Changed from 7 weeks while writing: the interactive
chart showed the 7-week window's fake negative echoes at long gaps.) It's still a whole number of weeks, so the
weekly rhythm cancels exactly as the 1a slider showed. In the post this is one
short paragraph: "the trend window must be longer than the streaks you want to keep."

## Visuals

| # | Shows | Why it helps | Static / interactive | Section |
|---|---|---|---|---|
| 1 | Eight weeks of the leftover, with runs of above/below-average days shaded | The situation: slow days come in streaks | static | The question |
| 2 | Today's leftover plotted against yesterday's, in order vs. shuffled (a callback to 1a's shuffle picture) | The core idea as a picture: a tilted cloud means yesterday predicts today, a round cloud means it doesn't | static | The idea |
| 3 | Two years of raw sales vs. the leftover, each with its 4-week average drawn on | Stationarity at a glance: the sales' average climbs from 112 to 183 cups, while the leftover's stays near 0 | static | The idea |
| 4 | **Lag slider (1–21 days) + switch between "raw sales" and "leftover"**: a scatter of today vs. *k* days ago with the echo number, next to bars of the echo at every gap, with the current gap highlighted | Turn the knob: the leftover's echo fades within about 3 days. The raw sales "echo" stays huge at every gap, peaks every 7 days, and is mostly trend and rhythm, not information | **interactive** (same Observable JS recipe as 1a) | See it |

## Worked example by hand

**Part 1: a real echo.** The café's leftover on days 95–102 (5–12 June 2025),
rounded to whole cups. These are real values from the data:

| Day | 95 | 96 | 97 | 98 | 99 | 100 | 101 | 102 |
|---|---|---|---|---|---|---|---|---|
| Leftover | 2 | 0 | 1 | 1 | 0 | −2 | −1 | −1 |

- Average: (2 + 0 + 1 + 1 + 0 − 2 − 1 − 1) / 8 = 0, so the values are already
  distances from the average.
- Squares add up to: 4 + 0 + 1 + 1 + 0 + 4 + 1 + 1 = **12**.
- Neighbours one day apart, multiplied: 2·0, 0·1, 1·1, 1·0, 0·(−2), (−2)(−1),
  (−1)(−1) → 0 + 0 + 1 + 0 + 0 + 2 + 1 = **4**. Echo at 1 day: 4 / 12 ≈ **0.33**.
- Two days apart: 2·1, 0·1, 1·0, 1·(−2), 0·(−1), (−2)(−1) → 2 + 0 + 0 − 2 + 0 + 2 = **2**.
  Echo at 2 days: 2 / 12 ≈ **0.17**. The echo fades with distance.
- Eight days is too few to pin the number down. Over all two years it comes out at 0.50
  (the luck built in: 0.5).

**Part 2: a fake echo.** A made-up week where sales rise by exactly one cup a
day with no luck at all: 101, 102, …, 107.

- Average 104, so the distances are −3, −2, −1, 0, 1, 2, 3. Squares add to **28**.
- Neighbours multiplied: 6 + 2 + 0 + 0 + 2 + 6 = **16**. Echo: 16 / 28 ≈ **0.57**.
- So a perfectly predictable line with zero luck shows a *bigger* "echo" than the
  real streaky luck. The number can't tell a trend from carried-over luck. That's
  why we make the series stationary first.

## Math (symbols introduced in this order)

- $y_t$ as in 1a (here: the leftover on day $t$). $k$: the gap in days ("lag").
- $\bar{y}$ ("y-bar"): the average of the series.
- Echo at gap $k$ (autocorrelation):
  $r_k = \dfrac{\text{sum of } (y_t - \bar{y})(y_{t-k} - \bar{y})}{\text{sum of } (y_t - \bar{y})^2}$.
  Built up in steps: (1) distances from the average; (2) a product is positive when
  both days are on the same side of average (they agree) and negative when they
  disagree; (3) dividing by the sum of squares keeps the answer between −1 and 1.
- Stationarity in words only, as three checks: the same average, the same spread and
  the same echoes, whichever stretch of time you look at. No formula.

## Where this shows up in ML

- **Checking any forecast:** a good model's errors should have no echo left. If they do,
  there is pattern the model missed. (Ljung–Box test in `statsmodels`; name only.)
- **Choosing inputs:** the echo plot shows how many past days are worth feeding a
  model. That's the "AR" (autoregressive) in ARIMA in step 2, and the input window length in step 4.
- **Making a series stationary:** take it apart (1a + this post), or *difference* it
  (today minus yesterday): the "I" in ARIMA, coming in step 2. The ADF test checks stationarity (name only).
- **Neural nets:** PatchTST and other models normalise each input window (RevIN) to cope with
  averages that drift: a non-stationarity fix (step 7).
- Next post (1c): testing a forecast honestly, without peeking at the future.

## Left out on purpose

- Partial autocorrelation (PACF) and reading ARIMA orders (step 2).
- The math behind the ADF and Ljung–Box tests, unit roots, strict vs. weak stationarity.
- The ±2/√n "is this bar really zero?" band. One sentence at most.
- Differencing in depth, seasonal differencing (step 2). Cross-correlation between two series.

## Outline

1. **The question:** slow days seem to come in streaks (visual 1). After a slow day, should the owner expect another?
2. **The idea, without symbols:** compare each day with the day before (visual 2). Tilted cloud = echo. Then the catch: trends make everything look like an echo, hence stationarity (visual 3). Analogy: an echo in a canyon fades with each bounce. Where it breaks: a canyon echo repeats the sound itself, while here only a *tendency* carries over. Callout with the one sentence.
3. **Now the math:** $\bar{y}$, $k$, $r_k$ built in three steps, each followed by a plain-words line. Stationarity as three checks. Why the trend window is now 7 weeks.
4. **Work one example by hand:** part 1 (real echo) and part 2 (fake echo).
5. **See it:** lag slider with the sales/leftover switch (visual 4).
6. **Where this shows up in ML:** as above.
7. **Recap:** 3–4 bullets.

Target: about a 10-minute read.
