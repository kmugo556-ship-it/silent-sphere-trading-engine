
from config import (
    MAX_RISK_PERCENT,
    MAX_DAILY_LOSS_PERCENT
)


def check_risk(account_balance, risk_percent):

    if account_balance <= 0:
        return {
            "approved": False,
            "reason": "Invalid account balance"
        }

    if risk_percent <= 0:
        return {
            "approved": False,
            "reason": "Risk must be positive"
        }

    if risk_percent > MAX_RISK_PERCENT:
        return {
            "approved": False,
            "reason": "Risk exceeds maximum limit"
        }

    risk_amount = account_balance * (
        risk_percent / 100
    )

    return {
        "approved": True,
        "risk_percent": risk_percent,
        "risk_amount": round(risk_amount, 2),
        "daily_loss_limit": round(
            account_balance *
            MAX_DAILY_LOSS_PERCENT / 100,
            2
        )
    }


def emergency_stop():
    return {
        "automation": "STOPPED",
        "live_trading": False,
        "message": "Emergency stop activated"
    }
