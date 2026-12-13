"""The spot–perpetual model as a Fractal entity and strategy."""

from dataclasses import dataclass
from math import nan

from fractal.core.base import (
    Action, ActionToTake, BaseEntity, BaseStrategy, BaseStrategyParams,
    GlobalState, InternalState, NamedEntity,
)


@dataclass
class Market(GlobalState):
    spot: float = 1.0
    perp: float = 1.0
    funding_price: float = 1.0
    liquidation_price: float = 1.0
    funding_rate: float = 0.0
    forecast: float = nan
    final: bool = False


@dataclass
class Portfolio(InternalState):
    collateral: float = 0.0
    spot_amount: float = 0.0
    short_amount: float = 0.0  # Magnitude; H in the PDF is negative.
    funding: float = 0.0
    trading_fees: float = 0.0
    slippage: float = 0.0
    fixed_costs: float = 0.0
    turnover: float = 0.0
    price_pnl: float = 0.0
    entries: int = 0
    exits: int = 0
    held_hours: int = 0
    rejected_entries: int = 0
    liquidated: bool = False


@dataclass
class Params(BaseStrategyParams):
    capital: float = 10_000.0
    alpha: float = 0.30
    initial_margin_rate: float = 0.025
    maintenance_rate: float = 0.0125
    spot_fee: float = 0.0007
    perp_fee: float = 0.00045
    spot_slippage: float = 0.0002
    perp_slippage: float = 0.0002
    fixed_cost: float = 0.0
    static: bool = False
    theta_in: float = 0.00001
    theta_out: float = 0.0


class BasisEntity(BaseEntity[Market, Portfolio]):
    def __init__(self, params: Params):
        self.params = params
        super().__init__()

    def _initialize_states(self):
        self._global_state = Market()
        self._internal_state = Portfolio(collateral=self.params.capital)

    @property
    def balance(self) -> float:
        return self.internal_state.collateral + self.internal_state.spot_amount * self.global_state.spot

    def update_state(self, state: Market) -> None:
        previous = self.global_state
        position = self.internal_state
        self._global_state = state
        if not position.short_amount:
            return

        variation_margin = -position.short_amount * (state.perp - previous.perp)
        funding = position.short_amount * state.funding_price * state.funding_rate
        position.collateral += variation_margin + funding
        position.price_pnl += position.spot_amount * (state.spot - previous.spot) + variation_margin
        position.funding += funding
        position.held_hours += 1

        # If perp and liquidation prices differ, revalue the short at mark for the margin check.
        margin_at_mark = position.collateral - position.short_amount * (state.liquidation_price - state.perp)
        maintenance = self.params.maintenance_rate * position.short_amount * state.liquidation_price
        if margin_at_mark <= maintenance:
            self.action_close()
            position.liquidated = True

    def costs(self, spot_notional, perp_notional):
        params = self.params
        fees = params.spot_fee * spot_notional + params.perp_fee * perp_notional
        slippage = params.spot_slippage * spot_notional + params.perp_slippage * perp_notional
        return fees, slippage, params.fixed_cost

    def charge(self, costs, turnover):
        position = self.internal_state
        fees, slippage, fixed_cost = costs
        position.trading_fees += fees
        position.slippage += slippage
        position.fixed_costs += fixed_cost
        position.turnover += turnover
        position.collateral -= sum(costs)

    def action_open(self) -> None:
        position = self.internal_state
        market = self.global_state
        if position.short_amount or position.liquidated:
            raise ValueError("An active or liquidated portfolio cannot enter")
        capital = position.collateral
        notional = (1 - self.params.alpha) * capital
        costs = self.costs(notional, notional)
        margin = self.params.alpha * capital - sum(costs)
        if capital <= 0 or margin < self.params.initial_margin_rate * notional:
            position.rejected_entries += 1
            return
        position.spot_amount = notional / market.spot
        position.short_amount = notional / market.perp
        position.collateral -= notional
        self.charge(costs, 2 * notional)
        position.entries += 1
        self.record_execution("open", traded_notional=2 * notional, fee_paid=costs[0])

    def action_close(self) -> None:
        position = self.internal_state
        market = self.global_state
        if not position.short_amount:
            raise ValueError("No basis position to close")
        spot_notional = position.spot_amount * market.spot
        perp_notional = position.short_amount * market.perp
        position.collateral += spot_notional
        costs = self.costs(spot_notional, perp_notional)
        self.charge(costs, spot_notional + perp_notional)
        position.spot_amount = position.short_amount = 0.0
        position.exits += 1
        self.record_execution("close", traded_notional=spot_notional + perp_notional, fee_paid=costs[0])


class FundingStrategy(BaseStrategy[Params]):
    PARAMS_CLS = Params

    def set_up(self) -> None:
        self.register_entity(NamedEntity("BASIS", BasisEntity(self._params)))

    def predict(self) -> list[ActionToTake]:
        entity = self.get_entity("BASIS")
        position = entity.internal_state
        market = entity.global_state
        if position.liquidated:
            return []
        if position.short_amount:
            if market.final or (not self._params.static and market.forecast < self._params.theta_out):
                return [ActionToTake("BASIS", Action("close", {}))]
        elif not market.final:
            if self._params.static and not (position.entries or position.rejected_entries):
                return [ActionToTake("BASIS", Action("open", {}))]
            if not self._params.static and market.forecast > self._params.theta_in:
                return [ActionToTake("BASIS", Action("open", {}))]
        return []
