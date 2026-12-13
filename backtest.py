"""Calibration and evaluation for the semiannual Fractal backtest."""

from dataclasses import replace
from itertools import product

import numpy as np
import pandas as pd
from fractal.core.base import Observation

from model import FundingStrategy, Market, Params

HOURS_PER_YEAR = 365 * 24
WINDOWS = (1, 3, 6, 12, 24, 48, 72, 168)
THRESHOLDS_BPS = (
    (0, -.15), (.05, -.10), (.10, -.15), (.10, -.05), (.10, 0), (.125, .025),
    (.15, -.05), (.15, .05), (.20, 0), (.25, .05), (.35, .10), (.50, .20),
)


def observations(window, k):
    columns = ["spot", "perp", "funding_price", "liquidation_price", "funding_rate", f"forecast_{k}"]
    return [
        Observation(timestamp=ts.to_pydatetime(), states={"BASIS": Market(*values, final=i == len(window) - 1)})
        for i, (ts, *values) in enumerate(window[columns].itertuples(name=None))
    ]


def replay(events, params):
    result = FundingStrategy(params=params).run(events)
    frame = result.to_dataframe()
    frame.index = pd.DatetimeIndex([event.timestamp for event in events], name="timestamp")
    return frame


def returns(equity, capital):
    """Include entry cost in the first holding-period return, without adding an hour."""
    denominators = equity.iloc[:-1].to_numpy().copy()
    denominators[0] = capital
    return pd.Series(equity.iloc[1:].to_numpy() / denominators - 1, index=equity.index[1:])


def equity_metrics(equity, capital, aave_returns):
    periodic = returns(equity, capital)
    excess = periodic - aave_returns.loc[periodic.index]
    sigma = excess.std(ddof=1)
    peak = equity.cummax().clip(lower=capital)
    ratio = equity.iloc[-1] / capital
    return {
        "pnl_usdc": float(equity.iloc[-1] - capital),
        "net_return": float(ratio - 1),
        "max_drawdown": float((1 - equity / peak).max()),
        "sharpe_vs_aave": float(np.sqrt(HOURS_PER_YEAR) * excess.mean() / sigma) if sigma > 1e-14 else None,
    }


def strategy_metrics(frame, params, aave_returns):
    final = frame.iloc[-1]
    totals = {
        key: float(final[f"BASIS_{key}"]) for key in
        ("funding", "price_pnl", "trading_fees", "slippage", "fixed_costs")
    }
    totals["total_cost"] = totals["trading_fees"] + totals["slippage"] + totals["fixed_costs"]
    metrics = equity_metrics(frame["net_balance"], params.capital, aave_returns)
    if abs(metrics["pnl_usdc"] - (totals["funding"] + totals["price_pnl"] - totals["total_cost"])) > 1e-7:
        raise AssertionError("Funding + price P&L − costs must equal realized P&L")
    return metrics | totals | {
        "entries": int(final["BASIS_entries"]),
        "exits": int(final["BASIS_exits"]),
        "exposure_fraction": float(final["BASIS_held_hours"]) / (len(frame) - 1),
        "rejected_entries": int(final["BASIS_rejected_entries"]),
        "liquidated": bool(final["BASIS_liquidated"]),
    }


def forecast_scores(window, k):
    # Row t forecasts t+1. Both series refer to settlements within this split.
    expected = window[f"forecast_{k}"].iloc[:-1].to_numpy() * 10_000
    actual = window["funding_rate"].iloc[1:].to_numpy() * 10_000
    error = expected - actual
    return {
        "mae_bps": float(np.abs(error).mean()),
        "rmse_bps": float(np.sqrt(np.mean(error ** 2))),
        "sign_accuracy": float(np.mean(np.sign(expected) == np.sign(actual))),
    }


def calibrate(window, params):
    records = []
    events = {k: observations(window, k) for k in WINDOWS}
    for k, (entry, exit_) in product(WINDOWS, THRESHOLDS_BPS):
        trial = replace(params, theta_in=entry / 10_000, theta_out=exit_ / 10_000)
        frame = replay(events[k], trial)
        metrics = strategy_metrics(frame, trial, window["aave_period_return"])
        records.append({"k": k, "entry_bps": entry, "exit_bps": exit_, **metrics})
    # Stable sort assigns exact ties to the earlier predeclared candidate.
    grid = pd.DataFrame(records).sort_values("net_return", ascending=False, kind="stable")
    return grid.reset_index(drop=True)


def paired_bootstrap(forecast, static, capital):
    """Percentiles for average daily log-return spread, with 7-day circular blocks."""
    diff = np.log1p(returns(forecast, capital)) - np.log1p(returns(static, capital))
    daily = diff.groupby((diff.index - pd.Timedelta("1ns")).floor("D")).sum().to_numpy()
    rng = np.random.default_rng(42)
    block_len = 7
    starts = rng.integers(len(daily), size=(4_000, int(np.ceil(len(daily) / block_len)), 1))
    indices = ((starts + np.arange(block_len)) % len(daily)).reshape(4_000, -1)[:, :len(daily)]
    interval = np.quantile(daily[indices].mean(axis=1) * 10_000, [0.025, 0.975])
    return {"days": len(daily), "mean_daily_log_excess_bps": float(daily.mean() * 10_000),
            "ci95_daily_log_excess_bps": interval.tolist()}
