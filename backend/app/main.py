from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(title=settings.app_name, version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}


@app.get("/api/v1/system/readiness")
def readiness() -> dict[str, object]:
    return {
        "environment": settings.environment,
        "trading_mode": settings.trading_mode.value,
        "live_trading_enabled": settings.live_trading_enabled,
        "execution_status": "DISABLED",
        "note": "Exchange execution is not wired in this foundation scaffold.",
    }
