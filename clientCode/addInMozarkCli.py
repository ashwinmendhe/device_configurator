import requests
import json
from datetime import datetime
import pytz
import platform
import json
import requests

# URL = "http://127.0.0.1:8000/v1/tag/"
URL = "https://operation.mozark.ai/v1/tag/"
# CE = "3.4.0.beta2"
# BINARY = "3.2.0.beta9"
CE = "$cli_tag"
BINARY = "$binaries"


def get_data(URL, id=None):
    params = {}
    if id is not None:
        params['controller_id'] = id

    headers = {'Content-Type': 'application/json'}
    r = requests.get(url=URL, headers=headers, params=params, verify=False)
    r.raise_for_status()
    
    data = r.json()

    # If it's a list, pick the latest record by timestamp
    if isinstance(data, list):
        if len(data) == 0:
            return None
        if len(data) == 1:
            return data[0]
        return max(
            data,
            key=lambda d: datetime.fromisoformat(d['current_CE_timestamp'])
            if d['current_CE_timestamp'] else datetime.min
        )

    # If it's already a dict, just return it
    return data

def get_tenant_data(URL, id=None):
    params = {}
    if id is not None:
        params['tenant_name'] = id

    headers = {'Content-Type': 'application/json'}
    r = requests.get(url=URL, headers=headers, params=params, verify=False)
    r.raise_for_status()
    
    data = r.json()
    return data


def post_data(URL,data):
    
    json_data = json.dumps(data)
    headers = {'content-Type':'application/json'}
    r = requests.post(url = URL, headers=headers,data = json_data, verify=False)
    data = r.json()
    # print("data created : ", data)
    return data

# Step 1: Initialize defaults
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

with open("config.json", "r") as f:
    config = json.load(f)
controller_id = config["app-testing"]["controllerId"]
data=get_data(URL,controller_id)

# print(tenant_data)
if data:
    payload["last_CE"] = data['current_CE']
    payload["last_CE_timestamp"] = data['current_CE_timestamp']
    payload["last_binary"] = data['current_binary']
    payload["current_FE"] = data['current_FE']
    payload["current_FE_timestamp"] = data['current_FE_timestamp']
    payload["current_BE"] = data['current_BE']
    payload["current_BE_timestamp"] = data['current_BE_timestamp']
    payload["last_FE"] = data['current_FE']
    payload["last_FE_timestamp"] = data['current_FE_timestamp']
    payload["last_BE"] = data['current_BE']
    payload["last_BE_timestamp"] = data['current_BE_timestamp']
else:
    tenant_data=get_tenant_data(URL,config["app-testing"]["tenantName"])
    if tenant_data:
        payload["current_FE"] = tenant_data[0]['current_FE']
        payload["current_FE_timestamp"] = tenant_data[0]['current_FE_timestamp']
        payload["current_BE"] = tenant_data[0]['current_BE']
        payload["current_BE_timestamp"] = tenant_data[0]['current_BE_timestamp']
        payload["last_FE"] = tenant_data[0]['current_FE']
        payload["last_FE_timestamp"] = tenant_data[0]['current_FE_timestamp']
        payload["last_BE"] = tenant_data[0]['current_BE']
        payload["last_BE_timestamp"] = tenant_data[0]['current_BE_timestamp']


ist = pytz.timezone('Asia/Kolkata')
payload["current_CE_timestamp"] = datetime.now(ist).strftime("%Y-%m-%dT%H:%M:%S")
# payload["current_CE_timestamp"] = datetime.now(ist).strftime("%Y-%m-%dT%H:%M:%S%z")

payload["tenant_name"] = config["app-testing"]["tenantName"]
payload["location"] = city = controller_id.split("-")[0]
payload["controller"] = "mac"
if platform.system().lower() == "linux":
    payload["controller"] = "linux"
payload["controller_id"] = controller_id
payload["current_CE"] = CE
payload["current_binary"] = BINARY
# msg=post_data(URL,payload)
print("data created")

