import requests
import json

# URL = "https://operation.mozark.ai/v1/tag/"
URL = "http://127.0.0.1:8012/v1/tag/"


def get_data(id = None):
    params = {}
    if id is not None:
        params['tenant_name'] = id
    #     # print("11",data)
    #     data["tenant_name"] = id
        # json_data = json.dumps(data)
    headers = {'content-Type':'application/json'}
    r = requests.get(url = URL, headers=headers, params = params)
    data = r.json()
    return data

def post_data():
    data = {
    "tenant_name": "staging4",
    "location": "mumbai",
    "controller": "mac",
    "controller_id": "mumbai-mac4-staging",
    "last_CE": "3.3.01",
    "last_CE_timestamp": "2025-08-04T16:28",
    "current_CE": "3.4.0",
    "current_CE_timestamp": "2025-08-29T16:28",
    "last_FE": "2.6.104.beta1",
    "last_FE_timestamp": "2025-08-05T16:28",
    "current_FE": "2.6.104",
    "current_FE_timestamp": "2025-08-29T16:29",
    "last_BE": "2.6.128",
    "last_BE_timestamp": "2025-08-16T16:29",
    "current_BE": "2.6.129",
    "current_BE_timestamp": "2025-08-29T16:29",
    "additional_field1": "",
    "additional_field2": "",
    "additional_field3": ""
}
    json_data = json.dumps(data)
    headers = {'content-Type':'application/json'}
    r = requests.post(url = URL, headers=headers,data = json_data)
    data = r.json()
    print(data)


def update_data():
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



def delete_data():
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
# post_data()

result = get_data("tenant_name_controllers=hotstar")
print(result)
# if result[0]["tenant_name"] == "demo":
#     print("yes")


