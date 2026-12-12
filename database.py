import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv() #lee el .env

DATABASE_URL = os.environ.get("DATABASE_URL")
print(DATABASE_URL is not None)

def get_db():
    conn = psycopg2.connect(
        DATABASE_URL,
        cursor_factory=RealDictCursor
    )
    cursor = conn.cursor()

    return conn, cursor

