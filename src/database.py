import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "crop_recommendations.db"
OLD_DB_PATH = ROOT / "Downloads/precision-farming-crop-recommendation/crop_recommendations.db"


def database_path():
    if not DB_PATH.exists() and OLD_DB_PATH.is_file():
        return OLD_DB_PATH
    return DB_PATH


def init_db():
    with closing(sqlite3.connect(database_path())) as connection, connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nitrogen REAL, phosphorus REAL, potassium REAL,
                temperature REAL, humidity REAL, ph REAL, rainfall REAL,
                recommendation TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_prediction(values, recommendation):
    with closing(sqlite3.connect(database_path())) as connection, connection:
        connection.execute("""
            INSERT INTO predictions
                (nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall, recommendation)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (*values, recommendation))


def recent_predictions():
    with closing(sqlite3.connect(database_path())) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute("""
            SELECT created_at AS "Saved (UTC)", recommendation AS Crop,
                   nitrogen AS N, phosphorus AS P, potassium AS K,
                   temperature AS "Temp (°C)", humidity AS "Humidity (%)",
                   ph AS pH, rainfall AS "Rain (mm)"
            FROM predictions ORDER BY id DESC LIMIT 5
        """)
        return [dict(row) for row in rows]
