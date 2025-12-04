import os
import sys
from pathlib import Path
import asyncpg
from dotenv import load_dotenv

# Robustly load .env from apps/api/.env
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
load_dotenv(ENV_PATH)

DATABASE_URL = os.getenv("DATABASE_URL")

async def get_connection():
    if not DATABASE_URL:
        print(f"Error: DATABASE_URL not found. Checked {ENV_PATH}", file=sys.stderr)
        raise RuntimeError("DATABASE_URL is not set")
    try:
        return await asyncpg.connect(DATABASE_URL)
    except Exception as e:
        print(f"Error connecting to DB: {e}", file=sys.stderr)
        raise

async def ping_db():
    conn = await get_connection()
    try:
        await conn.execute("select 1;")
    finally:
        await conn.close()
