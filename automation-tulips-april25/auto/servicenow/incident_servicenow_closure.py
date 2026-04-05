import os
import sys
import yaml
import requests

CONFIG_PATH = os.getenv("SN_CONFIG", "config.yaml")

def load_sn_config(path: str):
    """Load ServiceNow credentials from YAML."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Config file not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    # Expect top-level keys: instance, user, pass
    instance = data.get("instance")
    user = data.get("user")
    password = data.get("pass")
    if not instance or not user or not password:
        raise ValueError("YAML must contain keys: instance, user, pass")
    return instance, user, password

def close_incident_by_number(instance: str, user: str, password: str, number: str,
                             close_code: str = "Solved (Permanently)",
                             close_notes: str = "Issue resolved."):
    base = f"https://{instance}.service-now.com/api/now/table/incident"
    headers = {"Accept": "application/json", "Content-Type": "application/json"}

    # 1) Look up sys_id by incident number
    r = requests.get(
        base,
        params={"sysparm_query": f"number={number}",
                "sysparm_fields": "sys_id,number",
                "sysparm_limit": "1"},
        auth=(user, password),
        timeout=30,
    )
    r.raise_for_status()
    results = r.json().get("result", [])
    if not results:
        raise ValueError(f"Incident {number} not found")
    sys_id = results[0]["sys_id"]

    # 2) Close the incident (7 = Closed on most instances)
    payload = {"state": "7", "close_code": close_code, "close_notes": close_notes}
    p = requests.patch(f"{base}/{sys_id}", headers=headers, json=payload, auth=(user, password), timeout=30)
    p.raise_for_status()
    print(f"Closed {number}")
    print(f"Link: https://{instance}.service-now.com/nav_to.do?uri=incident.do?sys_id={sys_id}")

if __name__ == "__main__":
    try:
        instance, user, password = load_sn_config(CONFIG_PATH)
    except Exception as e:
        print(f"Config error: {e}")
        sys.exit(1)

    # 👉 Prompt for the incident number
    number = input("Enter the ServiceNow incident number (e.g., INC0012345): ").strip()
    if not number:
        print("No incident number provided. Exiting.")
        sys.exit(1)

    try:
        close_incident_by_number(instance, user, password, number)
    except requests.HTTPError as e:
        status = e.response.status_code if e.response else "HTTPError"
        body = e.response.text if e.response else str(e)
        print(f"HTTP error {status}: {body}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
