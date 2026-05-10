import requests

# Basic HTTP methods
requests.get("https://api.github.com/users/octocat")
requests.post("https://api.example.com/users", json={"name": "Hila"})
requests.put("https://api.example.com/users/1", json={"name": "Hila 2"})
requests.patch("https://api.example.com/users/1", json={"email": "x@y.com"})
requests.delete("https://api.example.com/users/1")

# Response properties
r = requests.get("https://api.example.com/users/1")
r.status_code  # 200, 404, 500 …
r.ok  # True if status < 400
r.raise_for_status()  # raises HTTPError if 4xx or 5xx
r.json()  # parse JSON response → dict/list
r.text  # response body as string
r.content  # response body as bytes
r.headers  # response headers dict (case-insensitive)
r.headers["content-type"]  # "application/json"
r.url  # final URL after redirects
r.elapsed  # timedelta of request duration

# Sending data
requests.get("https://api.example.com/search", params={
    "q": "python",
    "page": 1,
    "per_page": 20
})  # → https://api.example.com/search?q=python&page=1&per_page=20
# JSON body (sets Content-Type: application/json automatically)
requests.post(url, json={"key": "value"})
# Form data (x-www-form-urlencoded)
requests.post(url, data={"username": "hila", "password": "secret"})
# File upload (multipart/form-data) with open("report.pdf", "rb") as f:
requests.post(url, files={"file": ("report.pdf", f, "application/pdf")})

# Headers
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/json",
    "User-Agent": "MyApp/1.0",
    "X-Request-ID": "abc-123",
}
requests.get(url, headers=headers)

# Timeout — always set this in production
requests.get(url, timeout=5)  # 5s for both connect + read requests.get(
url, timeout=(3, 10)
)  # (connect_timeout, read_timeout) # No timeout = hangs forever if server stops responding!

# Streaming large responses
with requests.get("https://files.example.com/bigfile.zip", stream=True) as r:
    r.raise_for_status()
    with open("bigfile.zip", "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)
