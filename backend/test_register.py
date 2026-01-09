import requests

url = "http://127.0.0.1:5000/register"

# This is the user you want to register
data = {
    "name": "Eman Khan",
    "email": "eman@example.com",
    "gender": "female",
    "role": "passenger"
}

response = requests.post(url, json=data)
print(response.json())
