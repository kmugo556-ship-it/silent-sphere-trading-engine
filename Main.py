
from fastapi import FastAPI, HTTPException

from config import APP_NAME, VERSION
from models import MarketRequest, RiskRequest
from market_analysis import analyze_market
from risk_manager import check_risk, emergency_stop
from storage import initialize_database, save_analysis

app = FastAPI(
    title=APP_NAME,
    version=VERSION,
    description="Analysis-only trading engine"
)

initialize_database()


@app.get("/")
def home():
    return {
        "application": APP_NAME,
        "version": VERSION,
        "status": "ONLINE",
        "mode": "ANALYSIS ONLY"
    }


@app.get("/status")
def status():
    return {
        "engine": "ACTIVE",
        "analysis": True,
        "live_trading": False,
        "demo_mode": True,
        "automation": False
    }


@app.post("/analyze")
def analyze(request: MarketRequest):

    try:
        result = analyze_market(
            request.symbol,
            request.timeframe,
            request.price
        )

        save_analysis(result)

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@app.post("/risk-check")
def risk_check(request: RiskRequest):

    return check_risk(
        request.account_balance,
        request.risk_percent
    )


@app.post("/emergency-stop")
def stop_engine():
    return emergency_stop()
