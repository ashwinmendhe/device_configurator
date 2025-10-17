from typing import Any, Dict, List

def individual_serial(device: Dict[str, Any]) -> dict:
    """
    Convert a MongoDB device document into a clean dict schema for API response.
    """
    return {
        "id": str(device.get("_id", "")),
        "serial": device.get("serial"),
        "uuid": device.get("uuid"),
        "brand": device.get("brand"),
        "modelName": device.get("modelName"),
        "platform": device.get("platform"),
        "osVersion": device.get("osVersion"),
        "modelNumber": device.get("modelNumber"),
        "sdkVersions": device.get("sdkVersions", []),
        "deviceParameters": device.get("deviceParameters", {}),
        "test_session_peripheral_config": device.get("test_session_peripheral_config", {}),
        "logParameters": device.get("logParameters", {}),
        "kvsConfig": device.get("kvsConfig", {}),
        "testSessionEnvVariables": device.get("testSessionEnvVariables", {}),
        "version": device.get("version", "1.0"),
    }

def list_serial(devices: List[Dict[str, Any]]) -> list:
    """
    Convert a list of MongoDB device documents into list of dicts.
    """
    return [individual_serial(device) for device in devices]

