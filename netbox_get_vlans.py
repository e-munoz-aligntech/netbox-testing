import requests
import json
import urllib3


# Disable SSL warnings for self-signed certificates (dev only)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# === Configuration ===
NETBOX_URL = "https://netbox.aligntech.com"
API_TOKEN = "462da5cc23b7c619e4ecdefef8b05d697ec46e22"  # Replace this with your token
ENDPOINT = "/api/ipam/vlans/"  # Endpoint to retrieve devices
HEADERS = {
    "Authorization": f"Token {API_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json",
}

# === Send GET request ===
url = f"{NETBOX_URL}{ENDPOINT}"
response = requests.get(url, headers=HEADERS, verify=False)

# === Handle response ===
if response.status_code == 200:
    vlan_data = response.json()
    print(json.dumps(vlan_data, indent=2))  # Pretty-print raw JSON
else:
    print(f"❌ Failed to fetch VLANs: {response.status_code}")
    print(response.text)