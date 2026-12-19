from decimal import Decimal

from app.core.risk import RiskCode, evaluate_order


def base_order(**overrides):
    values = {
        "quantity": Decimal("0.01"),
        "reference_price": Decimal("50000"),
        "equity": Decimal("10000"),
        "open_positions": 0,
        "market_data_age_seconds": 2,
        "kill_switch": False,
    }
    values.update(overrides)
    return evaluate_order(**values)


def test_paper_order_passes_preliminary_gate():
    result = base_order()
    assert result.approved
    assert result.code == RiskCode.APPROVED


def test_kill_switch_blocks_order():
    result = base_order(kill_switch=True)
    assert not result.approved
    assert result.code == RiskCode.KILL_SWITCH_ACTIVE


def test_stale_market_data_blocks_order():
    result = base_order(market_data_age_seconds=20)
    assert not result.approved
    assert result.code == RiskCode.STALE_MARKET_DATA


def test_live_mode_is_blocked_by_default():
    result = base_order(live_requested=True, live_trading_enabled=False)
    assert not result.approved
    assert result.code == RiskCode.LIVE_TRADING_DISABLED


def test_position_cap_is_enforced():
    result = base_order(quantity=Decimal("1"))
    assert not result.approved
    assert result.code == RiskCode.RISK_LIMIT_EXCEEDED
