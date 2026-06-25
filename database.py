
import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        date TEXT,
        time TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_attendance(name):

    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")
    now = datetime.now().strftime("%H:%M:%S")

    cur.execute(
        "SELECT * FROM attendance WHERE name=? AND date=?",
        (name,today)
    )

    if not cur.fetchone():

        cur.execute(
            "INSERT INTO attendance(name,date,time) VALUES(?,?,?)",
            (name,today,now)
        )

        conn.commit()

    conn.close()
