from pathlib import Path
import pandas as pd
import sqlite3

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"

csv_path = DATA_DIR / "raw" / "ventas.csv"
db_path = DATA_DIR / "ventas.db"

df = pd.read_csv(csv_path)

conn = sqlite3.connect(db_path)
df.to_sql("ventas", conn, if_exists="replace", index=False)
conn.close()

print("Base de datos creada en data/ventas.db")