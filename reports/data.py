import sqlite3

VEHICLES = [
    ("ZZZEV1A27RA000101", "Sedan LR", 2024, "west", 18210),
    ("ZZZEV1A29RA000102", "Sedan LR", 2024, "west", 9455),
    ("ZZZEV1A20RA000103", "SUV AWD", 2025, "east", 3120),
]

CHARGING = [
    ("ZZZEV1A27RA000101", "2026-11-02", 41.2, "DC"),
    ("ZZZEV1A27RA000101", "2026-11-09", 12.5, "AC"),
    ("ZZZEV1A29RA000102", "2026-11-03", 55.0, "DC"),
    ("ZZZEV1A20RA000103", "2026-11-05", 22.8, "AC"),
    ("ZZZEV1A20RA000103", "2026-11-12", 30.1, "AC"),
]


def connect():
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.executescript(
        """
        CREATE TABLE vehicles (vin TEXT PRIMARY KEY, model TEXT, model_year INTEGER, region TEXT, odometer_km INTEGER);
        CREATE TABLE charging (vin TEXT, day TEXT, kwh REAL, kind TEXT);
        """
    )
    conn.executemany("INSERT INTO vehicles VALUES (?, ?, ?, ?, ?)", VEHICLES)
    conn.executemany("INSERT INTO charging VALUES (?, ?, ?, ?)", CHARGING)
    return conn
