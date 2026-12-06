import os
import sys
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "MachineProject.settings")

import django
django.setup()

from django.db import connection

sqlite_path = BASE_DIR / "db.sqlite3"

# Open SQLite in read-only mode
sqlite_conn = sqlite3.connect(
    f"file:{sqlite_path.as_posix()}?mode=ro",
    uri=True
)

sqlite_tables = sqlite_conn.execute("""
    SELECT name FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""").fetchall()

postgres_tables = connection.introspection.table_names()

print("\nDATABASE MIGRATION COMPARISON")
print("=" * 65)
print(f"{'TABLE':35} {'SQLITE':12} {'NEON':12}")
print("-" * 65)

for (table,) in sqlite_tables:
    sqlite_count = sqlite_conn.execute(
        f'SELECT COUNT(*) FROM "{table.replace(chr(34), chr(34)*2)}"'
    ).fetchone()[0]

    if table in postgres_tables:
        quoted = connection.ops.quote_name(table)

        with connection.cursor() as cursor:
            cursor.execute(f"SELECT COUNT(*) FROM {quoted}")
            postgres_count = cursor.fetchone()[0]

        print(f"{table:35} {sqlite_count:<12} {postgres_count:<12}")
    else:
        print(f"{table:35} {sqlite_count:<12} {'TABLE MISSING':12}")

print("=" * 65)

sqlite_conn.close()
connection.close()
