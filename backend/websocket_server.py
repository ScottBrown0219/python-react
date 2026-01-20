from fastapi import FastAPI, WebSocket
import asyncio
from database import connect_db, get_latest_data
from email_alert import send_alert_email

app = FastAPI()

@app.websocket("/ws/{imei}")
async def ws_device(websocket: WebSocket, imei: str):
    await websocket.accept()
    pool = await connect_db()
    try:
        for _ in range(180):
            data = await get_latest_data(pool, imei)
            await websocket.send_json(data)
            # ALERT
            if data and data['type'] == 'bphrt':
                hr = int(data['value'].split("/")[-1])
                if hr > 120:
                    alert = f"High HR detected for {imei}: {hr}"
                    await websocket.send_json({"alert": alert})
                    await send_alert_email("Heart Rate Alert", alert)
            await asyncio.sleep(1)
    except Exception as e:
        print("WebSocket error:", e)
    finally:
        await websocket.close()