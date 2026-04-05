import requests

# Replace with your details
INSTANCE = "dev341338"        # your instance name (no https, no domain)
USER = "admin"
PASS = "I*1nx$UYjZu1"

url = f"https://{INSTANCE}.service-now.com/api/now/table/incident"
headers = {"Accept": "application/json", "Content-Type": "application/json"}
payload = {
    "short_description": "User cannot access email created by khushnawaz",
    "description": "Login errors since 9 AM. Single user affected.",
    "urgency": "2",  # 1=High, 2=Medium, 3=Low (typical)
    "impact": "2"
}

resp = requests.post(url, headers=headers, json=payload, auth=(USER, PASS), timeout=30)
resp.raise_for_status()
result = resp.json()["result"]

print("Created incident:", result["number"])
print("Sys ID:", result["sys_id"])
print("Link:", f"https://{INSTANCE}.service-now.com/nav_to.do?uri=incident.do?sys_id={result['sys_id']}")
