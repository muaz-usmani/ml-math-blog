"""The made-up café used as the running example in the time series posts.

Daily coffee sales for a café that opens on Monday 3 March 2025. Every post in
the series uses the same data, so readers meet the same café each time. The
data is made up, so we know exactly what went into it and can check whether a
method recovers it:

    sales = trend + weekly + yearly + noise     (rounded to whole cups)

- trend:  word spreads after opening; growth is fast at first, then slows.
- weekly: the same rhythm every week (quiet Mondays, busy Saturdays).
- yearly: a little less coffee in summer, a little more in winter.
- noise:  day-to-day luck, which carries over a bit from one day to the next
          (a rainy spell lasts a few days).

The first two weeks are fixed small numbers, worked by hand in
posts/time-series-trend-seasonality.

    from figures.cafe import cafe_sales
    cafe = cafe_sales()          # about two years of days
    cafe.sales[:7]               # the first week
"""

from dataclasses import dataclass

import numpy as np

OPENING_DAY = np.datetime64("2025-03-03")  # a Monday
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# Cups above or below the trend on each weekday (adds up to zero over a week).
WEEKLY_PATTERN = np.array([-10, -8, -5, -2, 5, 12, 8])

# The opening fortnight, worked by hand in the first time series post.
# Built as trend 100, 101, ..., 113 + WEEKLY_PATTERN + small luck.
FIRST_TWO_WEEKS = np.array([91, 92, 97, 103, 107, 117, 114,
                            96, 101, 104, 106, 118, 124, 121])


@dataclass
class CafeSales:
    day: np.ndarray      # 1, 2, 3, ... (day 1 is opening day)
    date: np.ndarray     # calendar dates
    weekday: np.ndarray  # 0 = Monday ... 6 = Sunday
    sales: np.ndarray    # cups sold (whole numbers)
    trend: np.ndarray    # the true ingredients, for checking methods
    weekly: np.ndarray
    yearly: np.ndarray
    noise: np.ndarray    # whatever is left: sales - trend - weekly - yearly


def cafe_sales(days: int = 730, seed: int = 7) -> CafeSales:
    """Daily sales for the first `days` days after opening."""
    rng = np.random.default_rng(seed)
    t = np.arange(days)                                  # 0 on opening day
    trend = 100 + 80 * (1 - np.exp(-t / 70))             # ~1 extra cup a day at first, levelling off
    weekly = WEEKLY_PATTERN[t % 7]
    yearly = -6 * np.sin(2 * np.pi * t / 365.25)         # dips in summer, peaks in winter

    noise = np.zeros(days)
    n_fixed = len(FIRST_TWO_WEEKS)
    noise[:n_fixed] = FIRST_TWO_WEEKS - trend[:n_fixed] - weekly[:n_fixed] - yearly[:n_fixed]
    for i in range(n_fixed, days):                       # luck carries over half of yesterday's luck
        noise[i] = 0.5 * noise[i - 1] + rng.normal(0, 2.5)

    sales = np.round(trend + weekly + yearly + noise).astype(int)
    sales[:n_fixed] = FIRST_TWO_WEEKS
    noise = sales - trend - weekly - yearly              # so the four parts add up exactly
    return CafeSales(day=t + 1, date=OPENING_DAY + t, weekday=t % 7, sales=sales,
                     trend=trend, weekly=weekly, yearly=yearly, noise=noise)
