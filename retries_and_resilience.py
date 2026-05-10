import requests
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter

# ── Retry with urllib3 ────────────────────────────────────
retry_strategy = Retry(
    total=3,  # max 3 retries
    backoff_factor=1,  # wait 1, 2, 4 seconds between retries
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET", "POST"],  # retry these methods
    raise_on_status=False,
)

adapter = HTTPAdapter(max_retries=retry_strategy)
s = requests.Session()
s.mount("https://", adapter)
s.mount("http://", adapter)

# ── Manual retry with tenacity ────────────────────────────
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

@retry(
    stop=stop_after_attempt(4),
    wait=wait_exponential(multiplier=1, min=1, max=10),  # 1, 2, 4, 8s caps at 10
    retry=retry_if_exception_type(requests.exceptions.RequestException),
)
def fetch_with_retry(url: str):
    r = requests.get(url, timeout=5)
    r.raise_for_status()
    return r.json()

# ── Rate limiting with urllib3 ────────────────────────────
# If server returns 429 with Retry-After header:
import time

r = requests.get(url)
if r.status_code == 429:
    wait = int(r.headers.get("Retry-After", "60"))
    print(f"Rate limited. Waiting {wait}s...")
    time.sleep(wait)

# ── urllib3 directly — connection pooling ─────────────────
import urllib3

http = urllib3.PoolManager(num_pools=10, maxsize=20)
resp = http.request("GET", "https://httpbin.org/get")
data = resp.data  # bytes
