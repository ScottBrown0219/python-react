@router.get("/api/admin/users")
async def list_users():
    pool = await connect_db()
    async with pool.acquire() as conn:
        rows = await conn.fetch("SELECT id, email FROM users")
        return [dict(r) for r in rows]

@router.post("/api/admin/devices")
async def assign_device(data: dict):
    pool = await connect_db()
    async with pool.acquire() as conn:
        await conn.execute("""
            INSERT INTO devices (imei, user_id)
            VALUES ($1, $2)
            ON CONFLICT (imei) DO NOTHING
        """, data['imei'], data['user_id'])
        return {"status": "assigned"}