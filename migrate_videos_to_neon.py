
import os
import sqlite3
import django

# Load Django settings
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "MachineProject.settings"
)
django.setup()

from django.db import transaction, connections
from MachineApp.models import Video

SQLITE_DB = "db.sqlite3"

# 1. Read original records directly from SQLite
sqlite_conn = sqlite3.connect(SQLITE_DB)
sqlite_conn.row_factory = sqlite3.Row

records = sqlite_conn.execute(
    'SELECT id, title, description, created_at, video '
    'FROM "MachineApp_video" ORDER BY id'
).fetchall()

sqlite_conn.close()

print(f"SQLite records found: {len(records)}")

if not records:
    raise SystemExit("No SQLite records found. Migration cancelled.")

for record in records:
    print(
        record["id"],
        record["title"],
        record["video"]
    )

# 2. Check Neon before inserting
with connections["default"].cursor() as cursor:
    cursor.execute(
        'SELECT id FROM "MachineApp_video" ORDER BY id'
    )
    existing_ids = {row[0] for row in cursor.fetchall()}

print("Existing Neon video IDs:", existing_ids)

# 3. Refuse to overwrite existing records
conflicts = existing_ids.intersection(
    record["id"] for record in records
)

if conflicts:
    raise SystemExit(
        f"Migration cancelled. Conflicting IDs in Neon: {conflicts}"
    )

# 4. Insert records while preserving IDs and references
with transaction.atomic(using="default"):
    for record in records:
        Video.objects.using("default").create(
            id=record["id"],
            title=record["title"],
            description=record["description"],
            created_at=record["created_at"],
            video=record["video"]
        )

    # Synchronize PostgreSQL AutoField sequence
    with connections["default"].cursor() as cursor:
        cursor.execute("""
            SELECT setval(
                pg_get_serial_sequence(
                    '"MachineApp_video"',
                    'id'
                ),
                COALESCE(
                    (SELECT MAX(id) FROM "MachineApp_video"),
                    1
                ),
                EXISTS (
                    SELECT 1 FROM "MachineApp_video"
                )
            )
        """)

# 5. Verify records in Neon
migrated = Video.objects.using("default").filter(
    id__in=[record["id"] for record in records]
).order_by("id")

print("\nMigration verification:")

for video in migrated:
    print(
        video.id,
        video.title,
        video.video.name
    )

print("\nMigration completed.")
