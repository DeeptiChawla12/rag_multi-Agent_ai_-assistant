from sqlalchemy import text

from connection import engine

with engine.begin() as conn:

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS sales(
            id INTEGER PRIMARY KEY,
            city TEXT,
            month TEXT,
            sales INTEGER
        )
    """))

    conn.execute(text("DELETE FROM sales"))

    conn.execute(text("""
        INSERT INTO sales(city, month, sales)
        VALUES
        ('Sydney','January',120000),
        ('Sydney','February',90000),
        ('Melbourne','January',150000),
        ('Melbourne','February',170000)
    """))

print("Database Created")