import asyncio
from parser import parse_message
from commands import build_ack
from database import connect_db, insert_health_data

async def handle_client(reader, writer):
    pool = await connect_db()
    addr = writer.get_extra_info('peername')
    print(f"Connected from {addr}")

    while True:
        data = await reader.read(1024)
        if not data:
            break

        message = data.decode().strip()
        print(f"Received: {message}")

        parsed = parse_message(message)
        if not parsed:
            continue

        imei = parsed['imei']
        cmd = parsed['command']

        if cmd == 'lk':
            ack = build_ack(imei, 'LK')
            writer.write(ack.encode())
            await writer.drain()

        elif cmd == 'bphrt':
            try:
                sys_bp, dia_bp, hr = map(int, parsed['parts'])
                await insert_health_data(pool, imei, 'bphrt', f"{sys_bp}/{dia_bp}/{hr}")
                print(f"Stored BP/HR for {imei}")
            except Exception as e:
                print("Data error:", e)

    print(f"Disconnected from {addr}")
    writer.close()

async def main():
    server = await asyncio.start_server(handle_client, '0.0.0.0', 9000)
    async with server:
        print("TCP Server running on port 9000...")
        await server.serve_forever()

if __name__ == '__main__':
    asyncio.run(main())