# ── Authentication patterns ───────────────────────────────
# Basic Auth
requests.get(url, auth=("username", "password"))
# or as header
import base64
creds = base64.b64encode(b"user:pass").decode()
headers = {"Authorization": f"Basic {creds}"}

# Bearer token (JWT, OAuth2)
headers = {"Authorization": f"Bearer {access_token}"}

# API key in header
headers = {"X-API-Key": "my-api-key"}

# API key in query param
params = {"api_key": "my-api-key"}

# Custom auth class
from requests.auth import AuthBase
class HMACAuth(AuthBase):
    def __call__(self, r):
        r.headers["X-Signature"] = compute_hmac(r)
        return r

# ── SSL / certificates ────────────────────────────────────
requests.get(url, verify=True)  # verify SSL cert (default)
requests.get(url, verify="/path/to/ca.pem")  # custom CA bundle
requests.get(url, verify=False)  # disable SSL (NEVER in production!)

# ── Session — reuse connection, share config ──────────────
with requests.Session() as s:
    s.headers.update({
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    })
    s.timeout = 10  # default timeout for all requests
    
    users = s.get("/api/users").json()
    profile = s.get("/api/me").json()
    s.post("/api/posts", json={"title": "Hello"})
    
# Connection closed & resources released when with block exits
