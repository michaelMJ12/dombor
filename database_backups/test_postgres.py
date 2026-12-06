import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "MachineProject.settings"
)

import django
django.setup()

from django.conf import settings
from django.db import connection

db = settings.DATABASES["default"]

print("\nDATABASE CONFIGURATION")
print("Engine:", db["ENGINE"])
print("Database:", db["NAME"])
print("Host:", db["HOST"])
print("Port:", db["PORT"])
print("User:", db["USER"])

print("\nTESTING NEON CONNECTION...")

try:
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT current_database(), current_user, version()
        """)
        result = cursor.fetchone()

    print("\nCONNECTION SUCCESSFUL")
    print("Database:", result[0])
    print("User:", result[1])
    print("PostgreSQL:", result[2])

except Exception as error:
    print("\nCONNECTION FAILED")
    print(type(error).__name__)
    print(str(error))

finally:
    connection.close()
