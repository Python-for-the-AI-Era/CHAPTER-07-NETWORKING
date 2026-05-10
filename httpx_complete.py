import httpx
import asyncio

# ── Sync usage — identical to requests ───────────────────
r = httpx.get("https://api.github.com", timeout=5)
r.raise_for_status()
data = r.json()

# ── Async client — concurrent requests ───────────────────
async def fetch_all(urls: list[str]) -> list:
    async with httpx.AsyncClient(timeout=10) as client:
        # asyncio.gather runs all requests CONCURRENTLY
        tasks = [client.get(url) for url in urls]
        responses = await asyncio.gather(*tasks)
        return [r.json() for r in responses]

# Fetch 10 URLs in parallel instead of serial
results = asyncio.run(fetch_all([
    "https://api.github.com/users/torvalds",
    "https://api.github.com/users/gvanrossum",
    "https://api.github.com/users/defunkt",
]))

# ── Persistent client with base_url ──────────────────────
async def main():
    async with httpx.AsyncClient(
        base_url="https://api.example.com",
        headers={"Authorization": f"Bearer {TOKEN}"},
        timeout=httpx.Timeout(connect=3, read=10),
    ) as client:
        users = await client.get("/users")  # relative URL
        posts = await client.get("/posts")
        r = await client.post("/users", json={"name": "Hila"})

# ── HTTP/2 support ────────────────────────────────────────
client = httpx.Client(http2=True)  # pip install httpx[http2]
