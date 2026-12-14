import os

import psycopg

CONN_STR = os.getenv("DATABASE_ADMIN_URL")

def main():
    if not CONN_STR:
        raise SystemExit('Set DATABASE_ADMIN_URL to the PostgreSQL maintenance database connection string.')
    conn = psycopg.connect(CONN_STR, autocommit=True)
    with conn.cursor() as cur:
        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", ("aero_platform",))
        if not cur.fetchone():
            cur.execute("CREATE DATABASE aero_platform")
            print("[OK] Created database aero_platform")
        else:
            print("[OK] Database aero_platform already exists")
    conn.close()

if __name__ == "__main__":
    main()
