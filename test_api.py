
import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("LANGFLOW_URL")
api_key = os.getenv("LANGFLOW_API_KEY")
flow_id = os.getenv("LANGFLOW_FLOW_ID")

headers = {
    "Content-Type": "application/json",
    "x-api-key": api_key
}

payload = {
    "flow_id": flow_id,
    "input_value": "Kapan jadwal UAS?"
}

print("API Key terbaca:", bool(api_key))

response = requests.post(
    url,
    json=payload,
    headers=headers,
    timeout=120
)

print("Status:", response.status_code)

if response.status_code == 200:
    result = response.json()
    print(result["output"]["text"])
else:
    print(response.text)
