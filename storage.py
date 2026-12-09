
import sqlite3
from config import DATABASE_PATH


def initialize_database():

    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT NOT NULL,
            timeframe TEXT NOT NULL,
            price REAL NOT NULL,
            signal TEXT NOT NULL,
            confidence REAL NOT NULL,
            explanation TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(data):

    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("""
        INSERT INTO analyses (
            symbol,
            timeframe,
            price,
            signal,
            confidence,
            explanation
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["symbol"],
        data["timeframe"],
        data["price"],
        data["signal"],
        data["confidence"],
        data["explanation"]
    ))

    connection.commit()
    connection.close()
