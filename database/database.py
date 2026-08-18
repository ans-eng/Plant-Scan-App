import sqlite3
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DB_PATH = Path(__file__).parent / os.getenv('DB_NAME')
print(DB_PATH)
TB_NAME = os.getenv('TB_NAME')

def buat_koneksi():
    return sqlite3.connect(DB_PATH)

def fetch_one(params=()):
    if not params:
        return
    
    with buat_koneksi() as conn:
        data = conn.execute(f"SELECT * FROM {TB_NAME} WHERE Penyakit=(?)", params)
        return data.fetchall()