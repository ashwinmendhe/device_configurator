from fastapi import APIRouter, HTTPException
from models.test_devices import DeviceAutomationModel, DeviceAutomationResponse
from models.session_devices import SessionDefinitionModel
from config.database import collection
from schema.schemas import list_serial
from bson import ObjectId
from typing import List, Optional, Literal
from fastapi import Query
from fastapi import Body
from fastapi.responses import JSONResponse

router = APIRouter()



## Get all devices or filter by query parameters
@router.get("/")
async def get_deviceAutomation(
    id: str | None = Query(None), 
    serial: str | None = Query(None),
    uuid: str | None = Query(None),
    modelName: str | None = Query(None),
    brand: str | None = Query(None),
    platform: str | None = Query(None)):
    query = {}
    if id:
        try:
            query["_id"] = ObjectId(id)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid ID format")
    if serial:
        query["serial"] = serial
    if uuid:
        query["uuid"] = uuid
    if modelName:
        query["modelName"] = modelName  
    if brand:
        query["brand"] = brand
    if platform:
        query["location"] = platform
    devices = list_serial(collection.find(query))
    return {"status": "success", "data": devices}


# -------- POST -------- #
# @router.post("/", response_model=DeviceAutomationModel)
# async def create_deviceAutomation(device: DeviceAutomationModel):
#     result = collection.insert_one(device.dict())
#     new_device = collection.find_one({"_id": result.inserted_id})

#     return list_serial([new_device])[0]

# @router.post("/", response_model=DeviceAutomationModel)
# async def create_deviceAutomation(device: DeviceAutomationModel):
#     existing_device = collection.find_one({"serial": device.serial})
#     if not existing_device:
#         # raise HTTPException(status_code=400, detail=f"Device with serial {device.serial} already exists")
#         ## Insert device
#         result = collection.insert_one(device.dict())
#         new_device = collection.find_one({"_id": result.inserted_id})
#     else:
#         new_device = existing_device
#     test_type = device.deviceParameters.testType if device.deviceParameters and device.deviceParameters.testType else "mobile-interact"
#     try:

#         session_obj = SessionDefinitionModel.from_device(device, test_type)
#         clean_dict = session_obj.model_dump(exclude_none=True)
#         existing_session = collection.find_one({"sessionTypeId": session_obj.sessionTypeId})
#         if not existing_session:
#             collection.insert_one(clean_dict)
#     except Exception as e:
#         print(f"Error creating session definition: {e}, already exists")
#         pass

#     return list_serial([new_device])[0]



@router.post("/", response_model=DeviceAutomationResponse)
async def create_deviceAutomation(device: DeviceAutomationModel):
    response_data = {
        "device": None,
        "device_status": None,
        "session_status": None,
        "message": None,
    }

     # === Device Handling ===
    existing_device = collection.find_one({"serial": device.serial})
    if not existing_device:
        result = collection.insert_one(device.dict())
        new_device = collection.find_one({"_id": result.inserted_id})
        response_data["device_status"] = "created"
        response_data["message"] = f"Device with serial {device.serial} created successfully."
    else:
        new_device = existing_device
        response_data["device_status"] = "existing"
        response_data["message"] = f"Device with serial {device.serial} already exists."

    response_data["device"] = list_serial([new_device])[0]

    # === Session Handling ===
    test_type = (
        device.deviceParameters.testType
        if device.deviceParameters and device.deviceParameters.testType
        else "mobile-interact"
    )

    try:
        session_obj = SessionDefinitionModel.from_device(device, test_type)
        clean_dict = session_obj.model_dump(exclude_none=True)

        existing_session = collection.find_one({"sessionTypeId": session_obj.sessionTypeId})
        if not existing_session:
            collection.insert_one(clean_dict)
            response_data["session_status"] = "created"
            response_data["message"] += " Session created successfully."
        else:
            response_data["session_status"] = "existing"
            response_data["message"] += " Session already exists."
    except Exception as e:
        print(f"Error creating session definition: {e}")
        response_data["session_status"] = "error"
        response_data["message"] += " Error while creating session."

    return response_data


# -------- PUT -------- #
@router.put("/")
async def update_deviceAutomation(
    id: str | None = Query(None),
    serial: str | None = Query(None),
    uuid: str | None = Query(None),
    brand: str | None = Query(None),
    modelName: str | None = Query(None),
    platform: str | None = Query(None),
    updated_fields: dict = Body(...)
):
    query = {}
    if id:
        try:
            query["_id"] = ObjectId(id)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid ID format")

    if serial:
        query["serial"] = serial
    if uuid:
        query["uuid"] = uuid
    if brand:
        query["brand"] = brand
    if modelName:
        query["modelName"] = modelName
    if platform:
        query["platform"] = platform

    if not query:
        raise HTTPException(status_code=400, detail="At least one query parameter must be provided")

    if not updated_fields:
        raise HTTPException(status_code=400, detail="No fields to update provided")

    result = collection.update_many(query, {"$set": updated_fields})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="No matching devices found to update")

    updated_devices = list_serial(collection.find(query))
    return {"status": "success", "updated": result.matched_count, "data": updated_devices}


# -------- DELETE -------- #
@router.delete("/")
async def delete_deviceAutomation(
    id: str | None = Query(None),
    serial: str | None = Query(None),
    uuid: str | None = Query(None),
    brand: str | None = Query(None),
    modelName: str | None = Query(None),
    platform: str | None = Query(None)
):
    query = {}
    if id:
        try:
            query["_id"] = ObjectId(id)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid ID format")

    if serial:
        query["serial"] = serial
    if uuid:
        query["uuid"] = uuid
    if brand:
        query["brand"] = brand
    if modelName:
        query["modelName"] = modelName
    if platform:
        query["platform"] = platform

    if not query:
        raise HTTPException(status_code=400, detail="At least one filter parameter is required")

    result = collection.delete_many(query)

    session_deleted = 0
    if serial:
        session_result = collection.delete_many({"statusDeviceId": serial})
        session_deleted = session_result.deleted_count
    if result.deleted_count == 0 and session_deleted == 0:
        raise HTTPException(status_code=404, detail=f"No matching device(s) or session for {serial} found")

    return {"status": "success", "deleted": result.deleted_count, "sessions_deleted": session_deleted}