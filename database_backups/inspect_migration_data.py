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

db = sqlite3.connect(
    f"file:{(BASE_DIR / 'db.sqlite3').as_posix()}?mode=ro",
    uri=True
)
db.row_factory = sqlite3.Row

print("\n1. ORIGINAL SQLITE VIDEO RECORDS")
print("=" * 60)

columns = db.execute(
    'PRAGMA table_info("MachineApp_video")'
).fetchall()

for col in columns:
    print(f"{col['name']} ({col['type']})")

records = db.execute(
    'SELECT * FROM "MachineApp_video"'
).fetchall()

for record in records:
    print(dict(record))

print("\n2. SQLITE MIGRATION HISTORY")
print("=" * 60)

for row in db.execute(
    "SELECT app, name, applied FROM django_migrations ORDER BY app, name"
):
    print(tuple(row))

print("\n3. NEON MIGRATION HISTORY")
print("=" * 60)

with connection.cursor() as cursor:
    cursor.execute(
        'SELECT app, name, applied FROM django_migrations ORDER BY app, name'
    )

    for row in cursor.fetchall():
        print(row)

db.close()
connection.close()
