from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum


class RiskCode(StrEnum):
    APPROVED = "APPROVED"
    KILL_SWITCH_ACTIVE = "KILL_SWITCH_ACTIVE"
    LIVE_TRADING_DISABLED = "LIVE_TRADING_DISABLED"
    STALE_MARKET_DATA = "STALE_MARKET_DATA"
    INVALID_QUANTITY = "INVALID_QUANTITY"
    INVALID_PRICE = "INVALID_PRICE"
    POSITION_LIMIT_EXCEEDED = "POSITION_LIMIT_EXCEEDED"
    RISK_LIMIT_EXCEEDED = "RISK_LIMIT_EXCEEDED"


@dataclass(frozen=True)
class RiskLimits:
    max_risk_fraction: Decimal = Decimal("0.005")
    max_position_fraction: Decimal = Decimal("0.20")
    max_open_positions: int = 3

    def validate(self) -> None:
        if not (Decimal("0") < self.max_risk_fraction <= Decimal("0.01")):
            raise ValueError("max_risk_fraction must be in (0, 0.01]")
        if not (Decimal("0") < self.max_position_fraction <= Decimal("0.20")):
            raise ValueError("max_position_fraction must be in (0, 0.20]")
        if self.max_open_positions < 1:
            raise ValueError("max_open_positions must be positive")


@dataclass(frozen=True)
class RiskDecision:
    approved: bool
    code: RiskCode
    reason: str


def evaluate_order(
    *,
    quantity: Decimal,
    reference_price: Decimal,
    equity: Decimal,
    open_positions: int,
    market_data_age_seconds: float,
    kill_switch: bool,
    live_requested: bool = False,
    live_trading_enabled: bool = False,
    limits: RiskLimits = RiskLimits(),
) -> RiskDecision:
    limits.validate()

    if kill_switch:
        return RiskDecision(False, RiskCode.KILL_SWITCH_ACTIVE, "Emergency stop is active.")
    if live_requested and not live_trading_enabled:
        return RiskDecision(False, RiskCode.LIVE_TRADING_DISABLED, "Live execution is disabled.")
    if market_data_age_seconds < 0 or market_data_age_seconds > 15:
        return RiskDecision(False, RiskCode.STALE_MARKET_DATA, "Market data is stale.")
    if quantity <= 0:
        return RiskDecision(False, RiskCode.INVALID_QUANTITY, "Quantity must be positive.")
    if reference_price <= 0 or equity <= 0:
        return RiskDecision(False, RiskCode.INVALID_PRICE, "Price and equity must be positive.")
    if open_positions >= limits.max_open_positions:
        return RiskDecision(False, RiskCode.POSITION_LIMIT_EXCEEDED, "Maximum open positions reached.")
    if quantity * reference_price > equity * limits.max_position_fraction:
        return RiskDecision(False, RiskCode.RISK_LIMIT_EXCEEDED, "Position notional exceeds the configured cap.")

    return RiskDecision(True, RiskCode.APPROVED, "Order passed the preliminary risk gate.")
