from database.db import get_db_engine

try:
    engine = get_db_engine()
    with engine.connect() as conn:
        print("✅ MySQL connection successful")
except Exception as e:
    print("❌ Connection failed:", e)
