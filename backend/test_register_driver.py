import requests

url = "http://127.0.0.1:5000/register"

driver_data = {
    "name": "Ali Khan",
    "email": "ali.driver@example.com",
    "gender": "male",
    "role": "driver"
}

response = requests.post(url, json=driver_data)

print("Driver registration response:", response.json())

if response.status_code == 200:
    print("Use this driver ID for creating rides:", response.json()["user_id"])
