from fastapi import APIRouter, HTTPException
from models.test_devices import DeviceAutomationModel
from config.database import collection
from schema.schemas import list_serial
from bson import ObjectId
from typing import List
from fastapi import Query
from fastapi import Body

router = APIRouter()


## Get all devices or filter by query parameters
@router.get("/")
async def get_deviceAutomation(
    id: str | None = Query(None), 
    device_id: str | None = Query(None),
    device_name: str | None = Query(None),
    brand: str | None = Query(None),
    location: str | None = Query(None)):
    query = {}
    if id:
        try:
            query["_id"] = ObjectId(id)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid ID format")
    if device_id:
        query["device_id"] = device_id
    if device_name:
        query["device_name"] = device_name
    if brand:
        query["brand"] = brand
    if location:
        query["location"] = location
    devices = list_serial(collection.find(query))
    return {"status": "success", "data": devices}


## post or create data
# @router.post("/", response_model=DeviceAutomationModel)
@router.post("/")
async def create_deviceAutomation(device: DeviceAutomationModel):
    result = collection.insert_one(dict(device))
    new_device = collection.find_one({"_id": result.inserted_id})
    return list_serial([new_device])[0] 


## update data

@router.put("/")
async def update_deviceAutomation(
    id: str | None = Query(None),
    device_id: str | None = Query(None),
    device_name: str | None = Query(None),
    brand: str | None = Query(None),
    status: str | None = Query(None),
    location: str | None = Query(None),
    updated_fields: dict = Body(...)):

    query = {}
    if id:
        try:
            query["_id"] = ObjectId(id)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid ID format")
    if device_id:
        query["device_id"] = device_id
    if device_name:
        query["device_name"] = device_name
    if brand:
        query["brand"] = brand
    if status:
        query["status"] = status
    if location:
        query["location"] = location
    if not query:
        raise HTTPException(status_code=400, detail="At least one query parameter must be provided")
    
    if not updated_fields:
        raise HTTPException(status_code=400, detail="No fields to update provided") 
    
    result = collection.update_many(query, {"$set": updated_fields})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="No matching devices found to update")  
    updated_devices = list_serial(collection.find(query))
    return {"status": "success", "updated": result.matched_count, "data": updated_devices}   


@router.delete("/")
async def delete_deviceAutomation(
    id: str | None = Query(None),
    device_id: str | None = Query(None),
    device_name: str | None = Query(None),
    brand: str | None = Query(None),
    location: str | None = Query(None)
):
    query = {}
    if id:
        try:
            query["_id"] = ObjectId(id)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid ID format")
    if device_id:
        query["device_id"] = device_id
    if device_name:
        query["device_name"] = device_name
    if brand:
        query["brand"] = brand
    if location:
        query["location"] = location

    if not query:
        raise HTTPException(status_code=400, detail="At least one filter parameter is required")

    result = collection.delete_many(query)   # ✅ delete all matching

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="No matching device(s) found")

    return {"status": "success", "deleted": result.deleted_count} 

