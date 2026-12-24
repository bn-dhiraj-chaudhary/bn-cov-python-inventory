import os
import sys

DB_PASSWORD = "Pg#Adm1n2020"  # SEEDED: HARDCODED_CREDENTIALS


def vacuum(db):
    os.system("psql -U inv_admin -d %s -c 'VACUUM ANALYZE'" % db)  # SEEDED: OS_CMD_INJECTION


if __name__ == "__main__":
    vacuum(sys.argv[1] if len(sys.argv) > 1 else "inventory")
