import requests
import random

URL = "https://free-dash.lordcloud.in/api/games/flip"

HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOiJhYTU2NTk4Ny05ZDkwLTQ0MzItYjQ1ZS1mMTRiNjliNjA3NDIiLCJyb2xlIjoidXNlciIsImlhdCI6MTc2ODgzMTIwNCwiZXhwIjoxODAwMzY3MjA0fQ.1_GKPP84jNcZPeh2NlkItS5tdO7niCkZgzC-nWwjXnw",
    "Connection": "keep-alive",
    "Content-Type": "application/json",
    "Origin": "https://free-dash.lordcloud.in",
    "Referer": "https://free-dash.lordcloud.in/games",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/144.0.0.0",
}

COOKIES = {
    "uour_cookie_name": "your_cookie_value",
    "cf_clearance": "GO25u6Yc3vEd.hQbKb423hRlcG9uDIWHwYFk5XhJoL0-1768843363-1.2.1.1-iR1_M1TXBpovcekzuxXNKqBXAA0whglF_cOBaZk7lYzST84fHldgzbDN8FvFgByZxz4kcHM0RHp5shPemzTfaRSXmme.qqR8K2.sQeQAFzQjUA1Am2sjpuvtqgW6Kc31crOgidsa46gTiWh_fcmxHg0TyWmJxx3Jr0qHbFwpzNj5.tHokqX8XB0_Pdsp3lT55DixG1a1QEL2inih6rvqobxzPnwd1whprN08uLyY1DQ",
}

# choice = random.choice(["heads", "tails"])

PAYLOAD = {
    "betAmount": 1000000,
    "choice": "heads"
}

request_count = 0

while True:
    try:
        response = requests.post(
            URL,
            headers=HEADERS,
            cookies=COOKIES,
            json=PAYLOAD,
            timeout=10
        )

        request_count += 1
        print(f"[{request_count}] Status={response.status_code} Response={response.text}")

    except Exception as e:
        print(f"Error: {e}")
