import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "MachineProject.settings")

import django
django.setup()

from django.db import connection

print("\nNEON DATABASE TABLE STRUCTURE")
print("=" * 60)

for table in ["MachineApp_video", "MachineApp_quote"]:
    print(f"\nTABLE: {table}")

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT column_name, data_type, is_nullable
            FROM information_schema.columns
            WHERE table_schema = 'public'
            AND table_name = %s
            ORDER BY ordinal_position
        """, [table])

        for row in cursor.fetchall():
            print(row)

connection.close()
