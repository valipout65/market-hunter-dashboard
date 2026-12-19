# HAMED AI TRADER — Backend Foundation

This directory contains an additive FastAPI foundation for the trading platform.

## Current scope

- FastAPI health and readiness endpoints.
- Environment-backed configuration.
- PAPER as the default trading mode.
- LIVE trading disabled by default.
- A preliminary Decimal-based risk gate and emergency-stop check.
- Initial unit tests for the risk gate.

## Run locally

```bash
cd backend
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

On Windows PowerShell, activate with `.venv\\Scripts\\Activate.ps1`.

## Test

```bash
cd backend
pytest -q
```

## Safety boundary

This scaffold does not connect to an exchange and cannot submit orders. The risk gate is only a first layer; it is not a complete portfolio risk engine. Do not enable live trading by setting an environment variable alone. Live execution requires authenticated account ownership, encrypted API-key storage, exchange capability verification, idempotent order submission and reconciliation, persistent kill-switch state, and an explicit per-order authorization flow.

The current position cap checks order notional against equity. Stop-distance-based risk sizing, fees, slippage, funding, contract multipliers, margin and liquidation checks must be implemented before any trading integration.
