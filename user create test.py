import requests

API_BASE = "http://example.com"  # replace with your API base
username = "testuser"
password = "secret123"
balance = 100
apiKey = "your_api_key_here"

try:
    response = requests.post(
        f"{API_BASE}/createUser",
        headers={"Content-Type": "application/json"},
        json={
            "username": username,
            "password": password,
            "initialBalance": balance,
            "apiKey": apiKey
        }
    )

    # Parse JSON response
    data = response.json()
    print("Status:", response.status_code)
    print("Response:", data)

except requests.exceptions.RequestException as error:
    print("Error:", error)