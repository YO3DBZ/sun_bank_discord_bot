import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()
API_BASE = os.getenv('API_BASE')

def balance(user):
    print(f"Checking balance for {user}")
    try:
        response = requests.post(
            f"{API_BASE}/checkBalance",
            headers={"Content-Type": "application/json"},
            json={
                "username": user
            }
        )
        print("Status:", response.status_code)
        print("Raw response:", response.text)

        try:
            data = response.json()
        except ValueError:
            print("Invalid JSON response")
            return 0

        if data.get("success") is True:
            return data.get("balance", 0)
        else:
            return data
    except requests.exceptions.RequestException as error:
        print("Error:", error)
        return 0

bank_ballance = balance("alteris")