import requests
import json
from datetime import datetime
import pytz
import platform
import json



import requests

# def get_data(URL,id=None):
#     params = {}
#     if id is not None:
#         params['controller_id'] = id
#         # params['tenant_name'] = id
#         # print("11", params)

#     headers = {'Content-Type': 'application/json'}  # not required for GET, but fine
#     r = requests.get(url=URL, headers=headers, params=params)  # ✅ use params
#     r.raise_for_status()  # raises error if response code != 200
    
#     data = r.json()
#     # print(data)
#     return data

def get_data(URL, id=None):
    params = {}
    if id is not None:
        params['controller_id'] = id

    headers = {'Content-Type': 'application/json'}
    r = requests.get(url=URL, headers=headers, params=params)
    r.raise_for_status()
    
    data = r.json()

    # If API returns a list of records, pick the latest by timestamp
    if isinstance(data, list) and len(data) > 1:
        data = max(
            data,
            key=lambda d: datetime.fromisoformat(d['current_CE_timestamp'])
            if d['current_CE_timestamp'] else datetime.min
        )
    
    return data

def post_data(URL,data):
    
    json_data = json.dumps(data)
    headers = {'content-Type':'application/json'}
    r = requests.post(url = URL, headers=headers,data = json_data)
    data = r.json()
    print("data created : ", data)


def update_data(URL):
    data = {
        'id':8,
        'tenant_name':'icici',
        'location':'mumbai',
        # 'controller':'nuc',
        'controller_id':'nucashwin100',
        # 'last_CE':'2.6.3',
        # 'last_CE_timestamp':'2025-03-01',
        # 'current_CE':'3.3.0',
        # 'current_CE_timestamp':'2025-08-02'
    }
    json_data = json.dumps(data)
    headers = {'content-Type':'application/json'}
    r = requests.put(url = URL, headers=headers, data = json_data)
    data = r.json()
    print(data)



def delete_data(URL):
    data = {
        "id":11
    }
    json_data = json.dumps(data)
    headers = {'content-Type':'application/json'}
    r = requests.delete(url = URL, headers=headers, data = json_data)
    data = r.json()
    print(data)


# delete_data()
# update_data()
if __name__ == "__main__":
    
    URL = "https://operation.mozark.ai/v1/tag/"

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
    
    if data:
        payload["last_CE"] = data['current_CE']
        payload["last_CE_timestamp"] = data['current_CE_timestamp']
        payload["last_binary"] = data['current_binary']
    
    ist = pytz.timezone('Asia/Kolkata')
    # payload["current_CE_timestamp"] = datetime.now(ist).strftime("%Y-%m-%dT%H:%M:%S")
    payload["current_CE_timestamp"] = datetime.now(ist).strftime("%Y-%m-%dT%H:%M:%S%z")
    payload["tenant_name"] = config["app-testing"]["tenantName"]
    payload["location"] = city = controller_id.split("-")[0]
    payload["controller"] = "mac"
    if platform.system().lower() == "linux":
        payload["controller"] = "linux"
    payload["controller_id"] = controller_id
    payload["current_CE"] = "3.4.5"
    payload["current_binary"] = "3.2.0.beta6"
    msg=post_data(URL,payload)
    print(msg)

