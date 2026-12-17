# Series roadmap: time series modeling

The single source of truth for this series. Read it before planning the next
post, and update the status table after each post is agreed or published.
The leading `_` keeps this file off the website.

## Goal

Learn time series modeling from the basics up to modern neural forecasters,
one post at a time: plan → user agrees → write → publish → next. Never write
several posts at once. Keep the whole arc in mind, so each post sets up the
later ones.

## The 9 steps

1. **Time series basics:** trend, seasonality, stationarity, autocorrelation, train/test splits that respect time.
2. **Classical baselines:** moving averages, ARIMA, exponential smoothing. These are needed to judge whether a neural net actually helps.
3. **Neural network fundamentals:** feedforward nets, backpropagation, loss functions, regularization.
4. **Windowed MLPs and 1D CNNs:** turn a series into input windows, then learn patterns.
5. **RNNs, LSTMs, GRUs:** sequence memory and the vanishing gradient problem.
6. **Seq2seq and attention:** multi-step forecasting and encoder-decoder models.
7. **Transformers for time series:** Informer, PatchTST, and why simple linear models sometimes win.
8. **Probabilistic forecasting:** DeepAR, quantile loss, uncertainty.
9. **Advanced topics:** foundation models (Chronos, TimesFM), state space models like Mamba, anomaly detection.

A step becomes more than one post when it holds more than one idea (see
"One idea per post" in CLAUDE.md). Decide each split when the step comes up.

## Decisions so far

- **Step 1 is split into three posts:** 1a trend and seasonality, 1b
  autocorrelation and stationarity, 1c train/test splits that respect time.
- **Running example for the whole series:** a made-up café's daily coffee sales
  from `figures/cafe.py` (opens Monday 3 March 2025, about two years of days).
  It is built from trend + weekly rhythm + yearly rhythm + noise, so every post can check
  its method against the truth. The noise carries over half of the previous day's
  luck (AR(1), 0.5) on purpose, so post 1b has real autocorrelation to find.
  A real dataset may be added when the neural network steps start.
- Posts in the series use `categories: [time-series]`.
- Step 7 (transformers for time series) builds on the attention series
  (`posts/_series-attention.md`, decided 2026-12-17): that series leaves time
  series out, so step 7 covers it here and links back to the attention posts
  instead of re-explaining attention.

## Status

**On hold, by the user's decision of 2026-12-17, until they resume it.** (It
first paused on 2026-12-16 for the standalone RNN cell post, `posts/rnn-cell/`,
now published; step 5 can build on that post instead of repeating it.) When
the series resumes, new posts follow the section-by-section workflow in
CLAUDE.md.

| Post | Topic | Folder | Status |
|---|---|---|---|
| 1a | Trend and seasonality | `posts/time-series-trend-seasonality/` | published 2026-12-15 |
| 1b | Autocorrelation and stationarity | `posts/time-series-autocorrelation/` | published 2026-12-15 |
| 1c | Train/test splits that respect time | `posts/time-series-honest-testing/` | published 2026-12-15 |
| 2 | Classical baselines | | on hold; when resumed: decide how to split step 2, then plan its first post |
| 3+ | Steps 3–9 | | |
