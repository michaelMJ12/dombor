import sqlite3
from pathlib import Path

db = Path("db.sqlite3").resolve()
conn = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)

tables = conn.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
      AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""").fetchall()

print("\nSQLITE DATABASE TABLES AND RECORD COUNTS\n")

for (table,) in tables:
    safe_table = '"' + table.replace('"', '""') + '"'
    count = conn.execute(
        f"SELECT COUNT(*) FROM {safe_table}"
    ).fetchone()[0]

    print(f"{table}: {count} records")

conn.close()
