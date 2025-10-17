from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from models.test_devices import DeviceAutomationModel


class Capability(BaseModel):
    name : str
    args : Optional[Dict[str, Any]] = None
    def dict(self, *args, **kwargs):
        """Override dict() to drop null args"""
        data = super().dict(*args, **kwargs)
        if data.get("args") is None:
            data.pop("args")
        return data

class SessionDevice(BaseModel):
    platform : str
    capabilities : List[Capability]

class SessionConfig(BaseModel):
    devices : Dict[str, SessionDevice]

class SessionDefinitionModel(BaseModel):
    uuid : str
    type : str = "session-definition"
    deviceParameters : Dict[str, Any]
    brand : str
    sessionTypeId : str
    name : str
    statusDeviceId : str
    sessionConfig : SessionConfig
    controllerId : str

    @classmethod
    def from_device(cls, device: DeviceAutomationModel, test_type: str) -> "SessionDefinitionModel":
        """
        Factory method: build SessionDefinitionModel from DeviceAutomationModel
        depending on test_type.
        """
        if test_type == "mobile-interact":
            if device.platform == "ios":
                cap_name = "IOS"
            elif device.platform == "android":
                cap_name = "ANDROID"
            else:
                cap_name = "NA"

            return cls(
                uuid=f"{device.platform}_{device.serial}-all",
                deviceParameters={"testType": test_type},
                brand = device.brand,
                sessionTypeId = device.serial,
                name = device.modelName,
                statusDeviceId = device.serial,
                sessionConfig = SessionConfig(
                    devices = {
                        device.serial: SessionDevice(
                            platform=cap_name,
                            capabilities=[
                                Capability(name=f"{cap_name}_DEVICE_LOGGER_CAPABILITY"),
                                Capability(name=f"{cap_name}_INTERACTIONS_CAPABILITY"),
                                Capability(name=f"{cap_name}_STREAM_CAPABILITY", args={"shouldUseBroadcast": False}),
                                Capability(name=f"{cap_name}_APP_MANAGEMENT_CAPABILITY"),
                                Capability(name=f"{cap_name}_RECORD_CAPABILITY", args={"shouldUseBroadcast": False}),
                                Capability(name=f"{cap_name}_APP_PROFILING_CAPABILITY"),
                                Capability(name=f"{cap_name}_NETWORK_LOGGER_CAPABILITY"),
                             ],
                        )
                    }
                ),
                controllerId=device.deviceParameters.controllerId,
            )
        else:
            raise ValueError(f"Unsupported test_type: {test_type}")
                
       