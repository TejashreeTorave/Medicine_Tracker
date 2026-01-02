import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'medicine.db')

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Pharmacist table (for authentication)
cur.execute('''
CREATE TABLE IF NOT EXISTS pharmacists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    shop_name TEXT,
    city TEXT,
    address TEXT,
    contact TEXT
)
''')

# Note: server.py uses a different schema (pharmacists + medicines tables).
# This script will create a simple pharmacists and medicines table so it's
# compatible with the server when possible.

cur.execute('''
CREATE TABLE IF NOT EXISTS medicines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_name TEXT
)
''')

# Inventory-style table (optional for legacy use)
cur.execute('''
CREATE TABLE IF NOT EXISTS inventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pharmacist_id INTEGER,
    medicine_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(pharmacist_id) REFERENCES pharmacists(id),
    FOREIGN KEY(medicine_id) REFERENCES medicines(id)
)
''')

conn.commit()
conn.close()
print(f"✅ Database created/updated at {DB_PATH}.")
