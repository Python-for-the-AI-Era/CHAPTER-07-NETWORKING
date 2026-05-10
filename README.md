# CHAPTER 07 — NETWORKING

A comprehensive collection of Python networking examples covering HTTP clients, authentication, retries, async programming, and resilience patterns.

## 📁 Project Structure

```
CHAPTER 07 — NETWORKING/
├── requests_complete.py        # Complete requests library usage examples
├── sessions_and_auth.py        # Session management and authentication patterns
├── httpx_complete.py           # Modern HTTP client with sync/async support
├── aiohttp_client.py           # Async HTTP client with WebSocket support
├── retries_and_resilience.py   # Retry strategies and error handling
└── README.md                   # This file
```

## 🚀 Features

### HTTP Client Libraries
- **requests**: The de facto standard for HTTP in Python
- **httpx**: Modern HTTP client with sync/async support and HTTP/2
- **aiohttp**: Async HTTP client with WebSocket support
- **urllib3**: Low-level HTTP client with connection pooling

### Core Concepts Covered
- **Authentication**: Basic Auth, Bearer tokens, API keys, custom auth
- **Session Management**: Connection reuse and configuration sharing
- **Async Programming**: Concurrent requests with asyncio
- **Error Handling**: Retries, timeouts, rate limiting
- **Streaming**: Large file downloads and uploads
- **WebSockets**: Real-time communication

## 📋 Usage Examples

### Basic Requests (`requests_complete.py`)
```python
import requests

# HTTP methods
r = requests.get("https://api.github.com/users/octocat")
requests.post("https://api.example.com/users", json={"name": "Hila"})

# Response handling
r.status_code  # HTTP status code
r.ok          # True if status < 400
r.json()      # Parse JSON response
r.text        # Response body as string
r.content     # Response body as bytes

# Query parameters
requests.get("https://api.example.com/search", params={
    "q": "python",
    "page": 1
})

# Headers
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/json",
    "User-Agent": "MyApp/1.0"
}
requests.get(url, headers=headers)

# Timeouts - always set in production!
requests.get(url, timeout=5)  # 5 seconds
requests.get(url, timeout=(3, 10))  # (connect, read)

# Streaming large files
with requests.get("https://files.example.com/bigfile.zip", stream=True) as r:
    with open("bigfile.zip", "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)
```

### Sessions & Authentication (`sessions_and_auth.py`)
```python
import requests
import base64

# Session for connection reuse
with requests.Session() as s:
    s.headers.update({
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    })
    s.timeout = 10
    users = s.get("/api/users").json()
    profile = s.get("/api/me").json()

# Authentication patterns
# Basic Auth
requests.get(url, auth=("username", "password"))

# Bearer token
headers = {"Authorization": f"Bearer {access_token}"}

# API key in header
headers = {"X-API-Key": "my-api-key"}

# Custom auth class
from requests.auth import AuthBase
class HMACAuth(AuthBase):
    def __call__(self, r):
        r.headers["X-Signature"] = compute_hmac(r)
        return r
```

### Modern HTTP Client (`httpx_complete.py`)
```python
import httpx
import asyncio

# Sync usage (identical to requests)
r = httpx.get("https://api.github.com", timeout=5)
r.raise_for_status()
data = r.json()

# Async concurrent requests
async def fetch_all(urls: list[str]) -> list:
    async with httpx.AsyncClient(timeout=10) as client:
        tasks = [client.get(url) for url in urls]
        responses = await asyncio.gather(*tasks)
        return [r.json() for r in responses]

# Persistent client with base URL
async with httpx.AsyncClient(
    base_url="https://api.example.com",
    headers={"Authorization": f"Bearer {TOKEN}"},
    timeout=httpx.Timeout(connect=3, read=10),
) as client:
    users = await client.get("/users")
    posts = await client.get("/posts")

# HTTP/2 support
client = httpx.Client(http2=True)
```

### Async HTTP Client (`aiohttp_client.py`)
```python
import aiohttp
import asyncio

async def main():
    async with aiohttp.ClientSession() as session:
        # Basic GET
        async with session.get("https://httpbin.org/get") as resp:
            print(resp.status)
            data = await resp.json()
        
        # POST with JSON
        async with session.post(
            "https://httpbin.org/post",
            json={"name": "Hila"},
            headers={"Authorization": "Bearer TOKEN"}
        ) as resp:
            result = await resp.json()
        
        # Concurrent requests
        urls = [f"https://httpbin.org/delay/{i}" for i in range(5)]
        tasks = [session.get(u) for u in urls]
        responses = await asyncio.gather(*tasks)
        
        # Streaming large response
        async with session.get("https://files.example.com/big.bin") as resp:
            with open("big.bin", "wb") as f:
                async for chunk in resp.content.iter_chunked(8192):
                    f.write(chunk)
        
        # WebSocket client
        async with session.ws_connect("wss://ws.example.com/live") as ws:
            await ws.send_json({"type": "subscribe", "channel": "prices"})
            async for msg in ws:
                if msg.type == aiohttp.WSMsgType.TEXT:
                    print(msg.json())

asyncio.run(main())
```

### Retries & Resilience (`retries_and_resilience.py`)
```python
import requests
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter
from tenacity import retry, stop_after_attempt, wait_exponential

# urllib3 retry strategy
retry_strategy = Retry(
    total=3,  # max 3 retries
    backoff_factor=1,  # wait 1, 2, 4 seconds
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET", "POST"],
)

adapter = HTTPAdapter(max_retries=retry_strategy)
s = requests.Session()
s.mount("https://", adapter)
s.mount("http://", adapter)

# Manual retry with tenacity
@retry(
    stop=stop_after_attempt(4),
    wait=wait_exponential(multiplier=1, min=1, max=10),
    retry=retry_if_exception_type(requests.exceptions.RequestException),
)
def fetch_with_retry(url: str):
    r = requests.get(url, timeout=5)
    r.raise_for_status()
    return r.json()

# Rate limiting handling
r = requests.get(url)
if r.status_code == 429:
    wait = int(r.headers.get("Retry-After", "60"))
    print(f"Rate limited. Waiting {wait}s...")
    time.sleep(wait)

# Direct urllib3 usage for connection pooling
import urllib3
http = urllib3.PoolManager(num_pools=10, maxsize=20)
resp = http.request("GET", "https://httpbin.org/get")
```

## 🛠️ Requirements

### Core Dependencies
- **Python 3.8+** for async/await support
- **requests**: `pip install requests`
- **httpx**: `pip install httpx[http2]` (HTTP/2 support)
- **aiohttp**: `pip install aiohttp`
- **tenacity**: `pip install tenacity` (for retry decorators)

### Optional Dependencies
- **urllib3**: Usually installed with requests
- **asyncio**: Built into Python 3.7+

## 📚 Learning Objectives

This codebase demonstrates:

1. **HTTP Client Mastery**: Different libraries and their strengths
2. **Authentication Patterns**: Multiple auth methods and best practices
3. **Async Programming**: Concurrent HTTP requests with asyncio
4. **Error Resilience**: Retry strategies and graceful failure handling
5. **Performance Optimization**: Connection pooling, streaming, HTTP/2
6. **Real-time Communication**: WebSocket client implementation
7. **Production Readiness**: Timeouts, rate limiting, proper error handling

## 🔧 Getting Started

1. Install dependencies:
   ```bash
   pip install requests httpx[http2] aiohttp tenacity
   ```

2. Run individual examples:
   ```bash
   python requests_complete.py
   python sessions_and_auth.py
   python httpx_complete.py
   python aiohttp_client.py
   python retries_and_resilience.py
   ```

3. Modify examples with your own APIs and endpoints

## 📖 Best Practices Covered

- **Always set timeouts** to prevent hanging requests
- **Use sessions** for connection reuse and configuration sharing
- **Handle HTTP errors** with `raise_for_status()` and proper exception handling
- **Implement retries** with exponential backoff for transient failures
- **Stream large files** to avoid memory issues
- **Use async clients** for concurrent requests to improve performance
- **Respect rate limits** with proper backoff strategies
- **Secure authentication** with appropriate token management

## 🚀 Advanced Topics

- **HTTP/2 Support**: Multiplexed requests with httpx
- **WebSocket Communication**: Real-time bidirectional messaging
- **Connection Pooling**: Efficient resource management with urllib3
- **Custom Authentication**: HMAC signatures and custom auth classes
- **Retry Strategies**: Exponential backoff with jitter
- **Rate Limiting**: Handling 429 responses gracefully

## 🤝 Contributing

This is an educational repository. Feel free to:
- Add more networking examples and patterns
- Improve error handling and resilience
- Add tests for the examples
- Update documentation with additional use cases
- Compare different HTTP client performance

---

*Part of a larger educational series on Python programming and networking.*

