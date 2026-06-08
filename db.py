import sqlite3

def connect_db():
    return sqlite3.connect("hr.db")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    # Create table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        dept TEXT,
        role TEXT,
        salary REAL,
        type TEXT
    )
    """)

    # ✅ SAFE CHECK (avoid crash)
    try:
        cursor.execute("SELECT seq FROM sqlite_sequence WHERE name='employees'")
        result = cursor.fetchone()

        if not result:
            cursor.execute("INSERT INTO sqlite_sequence (name, seq) VALUES ('employees', 100)")
    except:
        pass  # ignore if sqlite_sequence not yet created

    conn.commit()
    conn.close()