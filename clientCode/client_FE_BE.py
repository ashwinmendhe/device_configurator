import argparse
import requests
import json
from datetime import datetime
import pytz

URL = "https://operation.mozark.ai/v1/tag/"
# URL = "http://127.0.0.1:8000/v1/tag/"

def get_data(URL, id=None):
    params = {}
    if id is not None:
        params['tenant_name'] = id
    headers = {'Content-Type': 'application/json'}
    r = requests.get(url=URL, headers=headers, params=params)
    r.raise_for_status()
    return r.json()

def post_data(URL, data):
    headers = {'Content-Type': 'application/json'}
    r = requests.post(url=URL, headers=headers, json=data)
    r.raise_for_status()
    return r.json()

def update_data(URL, data):
    headers = {'Content-Type': 'application/json'}
    r = requests.patch(url=URL, headers=headers, json=data)
    r.raise_for_status()
    return r.json()

def main():
    parser = argparse.ArgumentParser(description="Update FE/BE/CE tags for a tenant.")
    parser.add_argument("--tenant", required=True, help="Tenant name (e.g., demo)")
    parser.add_argument("--FE", help="Frontend version (e.g., 2.6.134)")
    parser.add_argument("--BE", help="Backend version (e.g., 2.6.134)")
    parser.add_argument("--CE", help="Client version (optional future use)")
    args = parser.parse_args()

    tenant_name = args.tenant
    FE_val = args.FE
    BE_val = args.BE
    CE_val = args.CE

    # Defaults for new record
    payload = {
        "tenant_name": None,
        "location": None,
        "controller": None,
        "controller_id": None,
        "last_CE": None,
        "last_binary": None,
        "last_CE_timestamp": None,
        "current_CE": None,
        "current_binary": None,
        "current_CE_timestamp": None,
        "last_FE": None,
        "last_FE_timestamp": None,
        "current_FE": None,
        "current_FE_timestamp": None,
        "last_BE": None,
        "last_BE_timestamp": None,
        "current_BE": None,
        "current_BE_timestamp": None,
        "additional_field1": None,
        "additional_field2": None,
        "additional_field3": None
    }

    # Current timestamp (India timezone)
    ist = pytz.timezone('Asia/Kolkata')
    timestamp_FE_BE = datetime.now(ist).strftime("%Y-%m-%dT%H:%M:%S")

    # Fetch existing data
    data_list = get_data(URL, tenant_name)

    if data_list:
        for row in data_list:
            patch_payload = {}

            if FE_val:
                patch_payload.update({
                    "last_FE": row.get("current_FE"),
                    "last_FE_timestamp": row.get("current_FE_timestamp"),
                    "current_FE": FE_val,
                    "current_FE_timestamp": timestamp_FE_BE,
                })

            if BE_val:
                patch_payload.update({
                    "last_BE": row.get("current_BE"),
                    "last_BE_timestamp": row.get("current_BE_timestamp"),
                    "current_BE": BE_val,
                    "current_BE_timestamp": timestamp_FE_BE,
                })

            if CE_val:
                patch_payload.update({
                    "last_CE": row.get("current_CE"),
                    "last_CE_timestamp": row.get("current_CE_timestamp"),
                    "current_CE": CE_val,
                    "current_CE_timestamp": timestamp_FE_BE,
                })

            if patch_payload:
                result = update_data(f"{URL}{row['id']}/", patch_payload)
                print(f"Tag(s) updated for ID {row['id']} → {patch_payload}")
    else:
        payload["tenant_name"] = tenant_name
        if FE_val:
            payload["current_FE"] = FE_val
            payload["current_FE_timestamp"] = timestamp_FE_BE
        if BE_val:
            payload["current_BE"] = BE_val
            payload["current_BE_timestamp"] = timestamp_FE_BE
        if CE_val:
            payload["current_CE"] = CE_val
            payload["current_CE_timestamp"] = timestamp_FE_BE

        result = post_data(URL, payload)
        print("New entry created →", result)

if __name__ == "__main__":
    main()
