# HAMED AI TRADER — Foundation Branch

## Why this branch exists

The connected account contains a static market-opportunity dashboard and a separate AI Hub repository. No repository named HAMED AI TRADER was present in the accessible repository list. To avoid replacing the existing dashboard, this work is isolated in the branch `feature/hamed-ai-trader-foundation` of `market-hunter-dashboard`.

## Added

- An additive FastAPI backend package under `backend/`.
- Safe configuration defaults: PAPER mode and LIVE disabled.
- A preliminary risk gate using Decimal arithmetic.
- Tests for kill switch, stale data, live-mode blocking, and notional cap.
- GitHub Actions CI for the backend test suite.

## Not implemented yet

- Exchange adapters or API-key storage.
- User authentication and account ownership.
- Persistent database, migrations, or outbox.
- Market-data streaming or candle storage.
- Strategy engine, backtester, or training workflow.
- Spot/Futures contract normalization.
- Actual order placement, reconciliation, or portfolio margin checks.
- Flutter Android/Windows clients.

## Safety

No exchange credentials are included. No exchange order can be placed by this branch. LIVE execution remains disabled. The preliminary risk gate is not sufficient for real-money trading.
