"""Small SQLite store for local quotes, forecasts, and forecast audits."""
import sqlite3
from pathlib import Path
DB_PATH = Path("data/gii.sqlite3")

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS local_quotes (
            id INTEGER PRIMARY KEY, market TEXT NOT NULL, price REAL NOT NULL,
            unit TEXT NOT NULL, source TEXT NOT NULL, observed_at TEXT NOT NULL)""")
        db.execute("""CREATE TABLE IF NOT EXISTS forecasts (
            id INTEGER PRIMARY KEY, created_at TEXT NOT NULL, horizon_days INTEGER NOT NULL,
            predicted_price REAL NOT NULL, lower_bound REAL, upper_bound REAL,
            actual_price REAL, evaluated_at TEXT, model TEXT NOT NULL, notes TEXT)""")

def save_local_quote(market, price, unit, source, observed_at):
    with connect() as db:
        db.execute("INSERT INTO local_quotes(market,price,unit,source,observed_at) VALUES(?,?,?,?,?)",
                   (market, price, unit, source, observed_at))

def latest_local_quote():
    with connect() as db:
        row = db.execute("SELECT * FROM local_quotes ORDER BY id DESC LIMIT 1").fetchone()
        return dict(row) if row else None

def save_forecast(created_at, horizon, predicted, lower, upper, model, notes):
    with connect() as db:
        db.execute("""INSERT INTO forecasts(created_at,horizon_days,predicted_price,lower_bound,upper_bound,model,notes)
                      VALUES(?,?,?,?,?,?,?)""",
                   (created_at, horizon, predicted, lower, upper, model, notes))

def forecasts():
    with connect() as db:
        return [dict(r) for r in db.execute("SELECT * FROM forecasts ORDER BY id DESC LIMIT 100")]
