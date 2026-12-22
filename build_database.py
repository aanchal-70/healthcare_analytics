"""Build the SQLite analytics database from the included CSVs (Python standard library only)."""
import csv, sqlite3
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DB=ROOT/'healthcare.sqlite'
if DB.exists(): DB.unlink()
with sqlite3.connect(DB) as c:
    c.executescript((ROOT/'sql/01_schema.sql').read_text(encoding='utf-8'))
    for tbl in ('Patients','Departments','Calendar','Encounters','BedCensus'):
        with (ROOT/'data'/f'{tbl}.csv').open(encoding='utf-8',newline='') as f:
            rows=csv.reader(f); fields=next(rows)
            c.executemany(f'INSERT INTO {tbl} VALUES ({",".join("?" for _ in fields)})', rows)
    c.executescript((ROOT/'sql/02_clean_and_model.sql').read_text(encoding='utf-8'))
    print("Foreign key errors:",c.execute("PRAGMA foreign_key_check").fetchall())
    print("Database integrity:",c.execute("PRAGMA integrity_check").fetchone()[0])
    c.commit()
print(DB)
