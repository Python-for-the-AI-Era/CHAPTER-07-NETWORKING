import aiohttp
import asyncio

async def main():
    # Always use ClientSession as context manager
    async with aiohttp.ClientSession() as session:
        # ── Basic GET ────────────────────────────────────
        async with session.get("https://httpbin.org/get") as resp:
            print(resp.status)  # 200
            data = await resp.json()  # await — body read async
        
        # ── POST with JSON ───────────────────────────────
        async with session.post(
            "https://httpbin.org/post",
            json={"name": "Hila"},
            headers={"Authorization": "Bearer TOKEN"}
        ) as resp:
            resp.raise_for_status()
            result = await resp.json()
        
        # ── Concurrent requests with asyncio.gather ──────
        urls = [f"https://httpbin.org/delay/{i}" for i in range(5)]
        tasks = [session.get(u) for u in urls]
        responses = await asyncio.gather(*tasks)
        # 5 requests run in parallel — total time ≈ max(delays)
        
        # ── Streaming large response ──────────────────────
        async with session.get("https://files.example.com/big.bin") as resp:
            with open("big.bin", "wb") as f:
                async for chunk in resp.content.iter_chunked(8192):
                    f.write(chunk)
        
        # ── WebSocket client ──────────────────────────────
        async with session.ws_connect("wss://ws.example.com/live") as ws:
            await ws.send_json({"type": "subscribe", "channel": "prices"})
            async for msg in ws:
                if msg.type == aiohttp.WSMsgType.TEXT:
                    print(msg.json())

asyncio.run(main())
