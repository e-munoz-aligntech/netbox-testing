import requests
import json
import urllib3
from datetime import datetime


# Disable SSL warnings for self-signed certificates (dev only)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# === NetBox API configuration ===
NETBOX_URL = "https://netbox.aligntech.com"
API_TOKEN = "462da5cc23b7c619e4ecdefef8b05d697ec46e22"  # Replace this with your token
SITE_SLUG = "juarez2"  # This is the URL-friendly site identifier

# === API endpoint with site filter ===
ENDPOINT = f"/api/ipam/vlans/?site={SITE_SLUG}"
HEADERS = {
    "Authorization": f"Token {API_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json",
}

# === Build full URL and send request ===
url = f"{NETBOX_URL}{ENDPOINT}"
response = requests.get(url, headers=HEADERS, verify=False)

# === Process response ===
if response.status_code == 200:
    vlan_data = response.json()

    # Add metadata like timestamp and site info
    output = {
        "site": SITE_SLUG,
        "created_at": datetime.now().isoformat(),
        "count": vlan_data.get("count", 0),
        "results": vlan_data.get("results", [])
    }

    # Save to a local JSON file
    with open("data/juarez2_vlans.json", "w") as f:
        json.dump(output, f, indent=2)

    print(f"✅ VLANs from site '{SITE_SLUG}' saved to juarez2_vlans.json")

else:
    print(f"❌ Failed to retrieve VLANs for site '{SITE_SLUG}': {response.status_code}")
    print(response.text)