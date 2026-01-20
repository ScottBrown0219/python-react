import asyncpg
from config import DB_CONFIG

async def connect_db():
    return await asyncpg.create_pool(**DB_CONFIG)

async def insert_health_data(pool, imei, data_type, value):
    async with pool.acquire() as conn:
        await conn.execute("""
            INSERT INTO health_data (imei, type, value, created_at)
            VALUES ($1, $2, $3, now())
        """, imei, data_type, value)

async def get_latest_data(pool, imei):
    async with pool.acquire() as conn:
        row = await conn.fetchrow("""
            SELECT * FROM health_data
            WHERE imei = $1
            ORDER BY created_at DESC
            LIMIT 1
        """, imei)
        return dict(row) if row else {}