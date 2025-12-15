from sqlalchemy import create_engine
from config.config import DB_CONFIG

def get_db_engine():
    engine = create_engine(
        f"mysql+mysqlconnector://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}/{DB_CONFIG['database']}"
    )
    return engine
