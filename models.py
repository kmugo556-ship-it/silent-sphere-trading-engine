
from pydantic import BaseModel, Field
from typing import Literal


class MarketRequest(BaseModel):
    symbol: str = Field(min_length=1, max_length=30)
    timeframe: str = Field(min_length=1, max_length=10)
    price: float = Field(gt=0)


class MarketAnalysis(BaseModel):
    symbol: str
    timeframe: str
    price: float
    signal: Literal["BUY", "SELL", "WAIT"]
    confidence: float
    explanation: str


class RiskRequest(BaseModel):
    account_balance: float = Field(gt=0)
    risk_percent: float = Field(gt=0, le=1.0)
