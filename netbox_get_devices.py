import requests

# === Configuration ===
NETBOX_URL = "https://netbox.aligntech.com"
API_TOKEN = "462da5cc23b7c619e4ecdefef8b05d697ec46e22"  # Replace this with your token
ENDPOINT = "/api/dcim/devices/"  # Endpoint to retrieve devices

# === Headers for Authentication ===
headers = {
    "Authorization": f"Token {API_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json",
}

# === Full URL for the request ===
url = f"{NETBOX_URL}{ENDPOINT}"

# === Send the GET request ===
response = requests.get(url, headers=headers, verify=False)

# === Check for success ===
if response.status_code == 200:
    devices = response.json()["results"]
    print(f"Found {len(devices)} devices:")
    
    for device in devices:
        print(f"- {device['name']} ({device['device_type']['model']})")
else:
    print(f"Failed to get devices: {response.status_code}")
    print(response.text)
