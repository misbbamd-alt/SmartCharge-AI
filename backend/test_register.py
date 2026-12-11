
import json
import urllib.request
import urllib.error

url = "http://127.0.0.1:5000/register"

data = {
    "full_name": "Test User",
    "email": "testuser@example.com",
    "phone": "9876543210",
    "password": "TestPass123",
    "account_type": "EV User"
}

request = urllib.request.Request(
    url,
    data=json.dumps(data).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(request) as response:
        print(response.status)
        print(response.read().decode("utf-8"))

except urllib.error.HTTPError as error:
    print(error.code)
    print(error.read().decode("utf-8"))

except Exception as error:
    print(error)
