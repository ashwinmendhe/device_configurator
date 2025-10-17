import requests
import json

URL = "http://127.0.0.1:8000/v1/devices/"


# def get_data(id = None):
#     data = {}
#     if id is not None:
#         data = {'id':id}
#         print("11",data)
#     json_data = json.dumps(data)
#     headers = {'content-Type':'application/json'}
#     r = requests.get(url = URL, headers=headers, data = json_data)
#     data = r.json()
#     print("16",data)


def get_data(id = None, device_id = None, device_name = None, brand = None, location = None):

    data = {}
    if id:
        data['id'] = id
    if device_id:
        data['device_id'] = device_id
    if device_name:
        data['device_name'] = device_name
    if brand:
        data['brand'] = brand
    if location:
        data['location'] = location 
    json_data = json.dumps(data)
    headers = {'content-Type':'application/json'}
    r = requests.get(url = URL, headers=headers, params=data)
    data = r.json()
    return data

def post_data():
    data = {'device_id': '224', 'device_name': 'mi2', 'brand': 'mi', 'status': 'connected', 'location': 'mumbai1', 'last_active': 'no'}
    json_data = json.dumps(data)
    headers = {'content-Type':'application/json'}
    r = requests.post(url = URL, headers=headers,data = json_data)
    data = r.json()
    print(data)


def update_device(id=None, device_id=None, device_name=None, brand=None, location=None, update_fields=None):
    params = {}
    if id:
        params["id"] = id
    if device_id:
        params["device_id"] = device_id
    if device_name:
        params["device_name"] = device_name
    if brand:
        params["brand"] = brand
    if location:
        params["location"] = location

    if not update_fields:
        raise ValueError("You must provide at least one field to update")
    headers = {'content-Type':'application/json'}
    r = requests.put(url = URL, headers=headers, params=params, json=update_fields)
    data = r.json()
    return r.json()



def delete_device(id=None, device_id=None, device_name=None, brand=None, location=None):
    params = {}
    if id:
        params["id"] = id
    if device_id:
        params["device_id"] = device_id
    if device_name:
        params["device_name"] = device_name
    if brand:
        params["brand"] = brand
    if location:
        params["location"] = location
    headers = {'content-Type':'application/json'}
    r = requests.delete(url = URL, headers=headers, params=params)
    # r = requests.delete(f"{URL}/", params=params)
    return r.json()


# post_data()

# print(get_data(device_name="mi2"))

# print(update_device(id="68c3d3ddfa325b837e0175b9", update_fields={"status": "disconnected", "location": "delhi"}))

# print(update_device(device_id="222", update_fields={"status": "disconnected", "device_name":"mi1234", "location": "delhi1"}))
print(delete_device(device_id="224"))
