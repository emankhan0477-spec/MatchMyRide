import requests

url = "http://127.0.0.1:5000/create_ride"

ride_data = {
    "driver_id": 2,  # 👈 replace with actual ID
    "start_location": "Karachi",
    "end_location": "Lahore",
    "date": "2026-01-10",
    "time": "09:00 AM",
    "cost": 1500
}

print("Sending request to backend...")
response = requests.post(url, json=ride_data)

print("Response status code:", response.status_code)
print("Response JSON:", response.json())
