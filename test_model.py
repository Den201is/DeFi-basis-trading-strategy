import unittest
from dataclasses import replace

import pandas as pd
from fractal.core.base import Observation

from backtest import replay
from model import Market, Params


class ModelTests(unittest.TestCase):
    def replay(self, markets, **overrides):
        parameters = replace(Params(
            capital=1_000, alpha=.30, spot_fee=0, perp_fee=0,
            spot_slippage=0, perp_slippage=0, theta_in=.0001, theta_out=0,
        ), **overrides)
        times = pd.date_range("2026-01-01", periods=len(markets), freq="h", tz="UTC")
        events = [
            Observation(ts.to_pydatetime(), {"BASIS": replace(state, final=i == len(markets) - 1)})
            for i, (ts, state) in enumerate(zip(times, markets, strict=True))
        ]
        return replay(events, parameters)

    def test_receives_next_funding_and_uses_equal_initial_notionals(self):
        start = Market(spot=100, perp=125, funding_price=100, liquidation_price=125,
                       funding_rate=.1, forecast=.001)
        end = Market(spot=110, perp=130, funding_price=100, liquidation_price=130, funding_rate=.01)
        path = self.replay([start, end])
        self.assertAlmostEqual(path["BASIS_spot_amount"].iloc[0], 7)
        self.assertAlmostEqual(path["BASIS_short_amount"].iloc[0], 5.6)
        self.assertAlmostEqual(path["BASIS_funding"].iloc[0], 0)
        self.assertAlmostEqual(path["BASIS_funding"].iloc[-1], 5.6)
        self.assertAlmostEqual(path["net_balance"].iloc[-1], 1047.6)

    def test_liquidation_preempts_signal_and_stops_strategy(self):
        calm = Market(spot=100, perp=100, funding_price=100, liquidation_price=100, forecast=.001)
        spike = replace(calm, spot=145, perp=145, liquidation_price=145, forecast=-.001)
        path = self.replay([calm, spike, calm, calm])
        self.assertTrue(path["BASIS_liquidated"].iloc[1])
        self.assertEqual(path["BASIS_entries"].iloc[-1], 1)
        self.assertEqual(path["BASIS_exits"].iloc[-1], 1)
        self.assertAlmostEqual(path["net_balance"].iloc[-1], path["net_balance"].iloc[1])

    def test_hysteresis_keeps_positions_on_threshold_equality(self):
        calm = Market(spot=100, perp=100, funding_price=100, liquidation_price=100)
        path = self.replay([replace(calm, forecast=.0001), replace(calm, forecast=.001),
                            replace(calm, forecast=0), replace(calm, forecast=-.001), calm])
        self.assertEqual(path["BASIS_entries"].tolist(), [0, 1, 1, 1, 1])
        self.assertEqual(path["BASIS_exits"].tolist(), [0, 0, 0, 1, 1])

    def test_initial_margin_includes_opening_costs(self):
        calm = Market(spot=100, perp=100, funding_price=100, liquidation_price=100, forecast=.001)
        path = self.replay([calm, calm], alpha=.03, spot_fee=.01)
        self.assertEqual(path["BASIS_rejected_entries"].iloc[-1], 1)
        self.assertAlmostEqual(path["net_balance"].iloc[-1], 1_000)


if __name__ == "__main__":
    unittest.main()
