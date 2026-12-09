
def analyze_market(symbol, timeframe, price):

    if price <= 0:
        raise ValueError("Price must be positive")

    return {
        "symbol": symbol,
        "timeframe": timeframe,
        "price": price,
        "signal": "WAIT",
        "confidence": 0.0,
        "explanation": (
            "Insufficient market data. "
            "Waiting for confirmation."
        )
    }
