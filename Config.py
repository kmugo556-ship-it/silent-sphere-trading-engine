
import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "Silent Sphere AI Trader"
VERSION = "1.0.0"

ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

# Safety defaults
LIVE_TRADING = False
DEMO_MODE = True
ANALYSIS_ONLY = True

MAX_RISK_PERCENT = 1.0
MAX_DAILY_LOSS_PERCENT = 2.0

DATABASE_PATH = os.getenv(
    "DATABASE_PATH",
    "silent_sphere.db"
)
