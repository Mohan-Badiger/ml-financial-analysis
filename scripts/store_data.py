from sqlalchemy import text
from database.db import get_db_engine

def store_analysis(result):
    engine = get_db_engine()

    query = text("""
        INSERT INTO ml (company_id, pros, cons)
        VALUES (:company_id, :pros, :cons)
    """)

    with engine.connect() as conn:
        conn.execute(query, {
            "company_id": result["company_id"],
            "pros": ", ".join(result["pros"]),
            "cons": ", ".join(result["cons"])
        })
        conn.commit()
