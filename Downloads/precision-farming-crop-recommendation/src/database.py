import sqlite3
from pathlib import Path
DB_PATH=Path(__file__).resolve().parents[1]/"crop_recommendations.db"
def init_db():
    con=sqlite3.connect(DB_PATH)
    con.execute('''CREATE TABLE IF NOT EXISTS predictions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,nitrogen REAL,phosphorus REAL,potassium REAL,
        temperature REAL,humidity REAL,ph REAL,rainfall REAL,recommendation TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    con.commit(); con.close()
def save_prediction(values,recommendation):
    con=sqlite3.connect(DB_PATH)
    con.execute('INSERT INTO predictions\n        (nitrogen,phosphorus,potassium,temperature,humidity,ph,rainfall,recommendation)\n        VALUES (?,?,?,?,?,?,?,?)',( *values,recommendation))
    con.commit(); con.close()
