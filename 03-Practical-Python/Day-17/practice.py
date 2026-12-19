import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url, timeout=10)

if response.status_code == 200:
    data = response.json()
    print("Name:", data["name"])
    print("Email:", data["email"])
else:
    print("Failed to fetch data")
