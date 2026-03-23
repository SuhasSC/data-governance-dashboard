import sqlite3
from config import DATABASE_PATH

def get_connection():
    return sqlite3.connect(DATABASE_PATH)

def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    with open("database/schema.sql", "r") as f:
        cursor.executescript(f.read())

    conn.commit()
    conn.close()

def get_latest_version(dataset_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT MAX(version) FROM datasets
        WHERE dataset_name = ?
    """, (dataset_name,))

    result = cursor.fetchone()[0]
    conn.close()

    return result if result else 0