# Plan: Testing a forecast honestly (splits that respect time)

Series: **Time series modeling**, post 1c (step 1, "Time series basics"). The last of
the basics. See `posts/_series-time-series.md`.
Status: **proposed, waiting for review.** Nothing is written until this is agreed.

## The one sentence

A forecast may only use what was known at the moment it was made, so test it the
same way: train on the past, score on the future, and step forward through time.
A score that looks too good usually means the test let the model peek.

## What the reader must already know

- Post 1a (weekday effect, centred moving average) and post 1b (the café's luck,
  echoes fading within a few days).
- The bias-variance post's idea of training vs. validation error (linked, not required).

## Running example

The café's two years. The owner now wants a **forecast for next week, every Sunday
night**, and wants to know how far off it will be. The forecaster is one simple rule,
easy to follow:

> **Level + weekday:** take the café's typical day lately (the average of the 14 nearest
> known days, with the weekday effect taken out), then add the weekday effect back in.

## The one idea, two traps

1. **Shuffled split.** Hide a random 20% of days and predict them from the rest. Every
   hidden day has known days *after* it, so the "nearest 14 days" include the future.
2. **Leaky inputs.** Using an input that was built with future days. The series' own
   example: the centred moving average from posts 1a and 1b averages days on *both*
   sides. Great for understanding the past, but cheating if it's fed to a forecast.

The fix for both: **walk-forward testing.** Stand on a Sunday, use only the days so far,
forecast the next 7, check them, move to the next Sunday, and repeat.

## Measured numbers (checked with code; average miss in cups, all on the café data)

| How it's tested | Average miss |
|---|---|
| Level + weekday, **shuffled split** | **2.05** |
| Level + weekday, **walk-forward** (each Sunday, next 7 days) | **2.86** |
| Leaky: centred 7-day average + weekday effect | **1.74** |
| Best possible tomorrow, knowing the café's true recipe and today's luck | 1.98 |
| Best possible a week ahead, knowing the true recipe | 2.35 |

Same rule, same data: the shuffled split makes it look **about 30% better** than it
really is. The leaky version beats even a forecaster who knows the true recipe.
That's impossible for an honest forecast, so it's the giveaway. (The best-possible
figure for exactly the walk-forward horizons, 1 to 7 days ahead, gets computed when
writing; it sits between 1.98 and 2.35.)

## Visuals

| # | Shows | Why it helps | Static / interactive | Section |
|---|---|---|---|---|
| 1 | Two timelines of the two years: a shuffled split (test days scattered among training days) vs. a time split (test days all at the end) | The situation: "which of these is a fair exam?" | static | The question |
| 2 | Weeks 2–4 of sales with week 3 hidden: the honest forecast (from week 2) and the peeking one (average of weeks 2 and 4) drawn over the truth | Makes the leak visible: the peeking forecast hugs the truth because it saw week 4 | static | Worked example |
| 3 | Bars of the scores in the table, with dashed lines for "best possible" | The payoff: leaky scores sit at or below the best possible, honest ones sit above it | static | See it |
| 4 | **Walk-forward stepper**: a slider picks the Sunday. The chart shows the days known so far (grey), next week's forecast (red), what really happened (black), and the running average miss | Turn the knob and watch the forecast origin move forward, with the future always hidden | **interactive** (same OJS recipe) | See it |

## Worked example by hand

The café's weeks 2–4 (real numbers from the data):

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| Week 2 (days 8–14) | 96 | 101 | 104 | 106 | 118 | 124 | 121 |
| **Week 3 (days 15–21), to forecast** | 103 | 107 | 110 | 111 | 119 | 125 | 124 |
| Week 4 (days 22–28) | 111 | 111 | 114 | 119 | 128 | 135 | 129 |

- **Honest** (standing on Sunday, day 14): forecast each day as the same weekday
  last week. Misses: 7, 6, 6, 5, 1, 1, 3. Total 29, average **29 / 7 ≈ 4.1 cups**.
- **Peeking** (week 3 hidden in a shuffle, weeks 2 and 4 both known): forecast each day
  as the average of the same weekday the week before and the week after.
  Forecasts: 103.5, 106, 109, 112.5, 123, 129.5, 125. Misses: 0.5, 1, 1, 1.5, 4, 4.5, 1.
  Total 13.5, average **13.5 / 7 ≈ 1.9 cups**.
- Peeking halves the error, on paper. On the real Sunday night, week 4 doesn't exist yet.

(The hand example uses "same weekday last week" because it's easy to do by pencil.
The "See it" section uses the level + weekday rule for the full two years. Both make
the same point.)

## Math (symbols introduced in this order)

- $T$: the **forecast origin**, the last day whose sales you know. $h$: how many days ahead
  (the **horizon**). $\hat{y}_{T+h}$: the forecast for day $T + h$, made on day $T$.
- The rule, in symbols and words: $\hat{y}_{T+h}$ may use only $y_1, y_2, \dots, y_T$.
- Score: mean absolute error, $\text{MAE} = \dfrac{|y_1 - \hat{y}_1| + \dots + |y_n - \hat{y}_n|}{n}$,
  with $|\ |$ explained as "the size of the miss, ignoring whether it was over or under".
  Chosen over squared error because it reads directly as "cups off on average".
- Walk-forward in words: for $T$ = each Sunday, forecast $h = 1, \dots, 7$, score, move $T$ on a week.

## Where this shows up in ML

- **Tools:** scikit-learn's `TimeSeriesSplit`; "backtesting" or "rolling-origin cross-validation"
  in forecasting libraries (e.g. `cross_validation` in Nixtla's statsforecast, `historical_forecasts` in darts).
- **Everyday leaks to watch for:** centred or "two-sided" smoothing; rescaling with the
  average of the *whole* series; filling gaps by drawing a line to a later value; and
  using the weather that actually happened instead of the forecast you'd have had.
- **Neural nets later in the series:** the validation chunk is always *later* than the
  training chunk, and every score in steps 2–9 will be walk-forward.
- **Baselines:** "same weekday last week" is the *seasonal naive* forecast, the yardstick
  every model in step 2 has to beat.

## Left out on purpose

- Gaps and "purging" between train and test (finance-style), nested tuning.
- Other scores (RMSE, MAPE, MASE): one sentence at most. Prediction intervals (step 8).
- Splitting many series at once (global models), and testing whether two scores really differ.

## Outline

1. **The question:** the owner wants weekly forecasts and an honest error figure. Two ways to set up the exam (visual 1).
2. **The idea, without symbols:** a forecast can only use the past, and so must its test. The two traps (shuffle, leaky inputs). Analogy: marking a student's prediction of next week's weather after they've seen the newspaper; it breaks because a model doesn't *know* it peeked. Callout with the one sentence.
3. **Now the math:** origin $T$, horizon $h$, the "only $y_1 \dots y_T$" rule, MAE, walk-forward.
4. **Work one example by hand:** weeks 2–4 (visual 2).
5. **See it:** the score bars (visual 3), the walk-forward stepper (visual 4).
6. **Where this shows up in ML:** as above, and the handover to step 2 (classical baselines).
7. **Recap:** 3–4 bullets.

Target: about a 10-minute read.

## Decisions for the user

1. Scope: one idea ("only use what was known") covering both traps, the shuffled split and leaky inputs.
2. Score: average miss in cups (MAE) instead of squared error, because it's easier to read.
3. The walk-forward stepper as the interactive figure (or static only).
