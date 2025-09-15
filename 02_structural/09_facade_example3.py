# WITHOUT FACADE: defining and sending a POST request:
import json
from urllib import request, parse

# --- The Complex Subsystem: urllib ---
data = {'key': 'value'}
encoded_data = json.dumps(data).encode('utf-8')

# Manually build the request object, set headers, etc.
req = request.Request(
    "https://httpbin.org/post",
    data=encoded_data,
    headers={'Content-Type': 'application/json'}
)

# Manually open the request and handle the response
with request.urlopen(req) as response:
    response_body = response.read().decode('utf-8')
    print(response_body)


# WITH FACADE: defining and sending a POST request:

import requests

# --- The Simplified Facade: requests ---
data = {'key': 'value'}

# A single, intuitive function call
response = requests.post("https://httpbin.org/post", json=data)

print(response.json())