from __future__ import annotations
from pydantic import BaseModel, Field, model_validator
from typing import List, Optional, Any, Union, Literal
from datetime import datetime
from enum import Enum

# -------- Enums -------- #
class PlatformOS(str, Enum):
    MAC = "mac"
    WINDOWS = "windows"
    LINUX = "nuc"

class FlipMethod(str, Enum):
    clockwise = "clockwise"
    anticlock = "anticlock"
    none = None

class DeviceTestType(str, Enum):
    MOBILE_INTERACT = "mobile-interact"
    APP_AUTOMATION = "app-automation"
    LR_INTERACT = "lr-interact"

class DeviceCategory(str, Enum):
    MOBILE = "mobile"
    TABLET = "tablet"
    DESKTOP = "desktop"
    TV = "tv"

# -------- User Model -------- #
class UserModel(BaseModel):
    username: Optional[str] = Field(None, description="The unique username of the user")
    email: Optional[str] = Field(None, description="The email address of the user")

# -------- Device Parameters -------- #
class DeviceParameters(BaseModel):
    controllerId: str
    city: str = "NA"
    country: str = "NA"
    network: str = "NA"
    mobile: str = "NA"
    liveLog: str = ""
    deviceStatus: str = "unavailable"
    status: str = "unavailable"
    appiumPort: Optional[str] = None
    mjpegServerPort: Optional[str] = None
    systemPort: Optional[str] = None
    chromedriverPort: Optional[str] = None
    channelName: Optional[str] = None
    height: str = "1080"
    width: str = "488"
    wdaport: Optional[str] = None
    platformos: PlatformOS = PlatformOS.MAC
    testType: DeviceTestType = DeviceTestType.MOBILE_INTERACT
    scheduleId: Optional[str] = None
    user: UserModel = Field(default_factory=UserModel)
    roboticArm: Optional[str] = None
    proxyIp: Optional[str] = None
    proxyPort: Optional[int] = None
    deviceCategory: Optional[DeviceCategory] = None
    mitmWebsocketPort: Optional[int] = None
    writeLock: bool = False
    testId: Optional[str] = None
    mitmWebsocketIp: Optional[str] = None
    useBroadcastStreaming: bool = False
    frameWebsocketIp: Optional[str] = None
    frameWebsocketPort: Optional[int] = None
    iosBroadcastAppId: Optional[str] = None
    webInspectorPort: Optional[int] = None
    webcamindex: str = ""
    mitmwebLocalhostPort: Optional[int] = None
    carrierInfo: Optional[str] = None
    lastUpdatedTime: Optional[datetime] = None
    neverUnavailable: bool = False

    @property
    def screenSize(self) -> str:
        return f"{self.width}x{self.height}"

    def dict(self, *args, **kwargs):
        data = super().dict(*args, **kwargs)
        data["screenSize"] = self.screenSize
        return data

# -------- Deskew / Transformation -------- #
class TransformationConfig(BaseModel):
    top_left: List[int] = Field(default_factory=lambda: [1058, 678])
    top_right: List[int] = Field(default_factory=lambda: [2858, 682])
    bottom_left: List[int] = Field(default_factory=lambda: [1026, 1486])
    bottom_right: List[int] = Field(default_factory=lambda: [2858, 1544])

class DeskewConfig(BaseModel):
    should_deskew: bool = False
    transformation_config: TransformationConfig = Field(default_factory=TransformationConfig)
    out_height: int = 3840
    out_width: int = 1728
    flip_method: Optional[FlipMethod] = Field(
        default=FlipMethod.clockwise,
        description="Flip method for deskew. Allowed: None, anticlock, clockwise."
    )


# -------- Capabilities -------- #
class BaseCapabilityArgs(BaseModel):
    deskew_config: dict = Field(
        default_factory=lambda: {"$placeholder": "small-deskew-config"}
    )

class StreamCapabilityArgs(BaseCapabilityArgs):
    channel_name: Optional[str] = None

class RecordCapabilityArgs(BaseCapabilityArgs):
    pass  # no channel_name here

class ScreenshotCapabilityArgs(BaseCapabilityArgs):
    screenshot_server_port: int = 3001
    capture_interval: int = 30
class Capability(BaseModel):
    name: str
    args: Union[StreamCapabilityArgs, RecordCapabilityArgs, ScreenshotCapabilityArgs]

class DeviceConfig(BaseModel):
    platform: str = "WEBCAM"
    capabilities: List[Capability] = Field(
        default_factory=lambda: [
            Capability(
                name="WEBCAM_STREAM_CAPABILITY",
                args=StreamCapabilityArgs()
            ),
            Capability(
                name="WEBCAM_RECORD_CAPABILITY",
                args=RecordCapabilityArgs()
            ),
            Capability(
                name="WEBCAM_SCREENSHOT_CAPABILITY",
                args=ScreenshotCapabilityArgs()
            ),
        ]
    )
# -------- Peripheral Config -------- #
class PeripheralPlaceholders(BaseModel):
    small_deskew_config: DeskewConfig = DeskewConfig()

class PeripheralDevices(BaseModel):
    usb_hd_camera1_nuc1: DeviceConfig = DeviceConfig()

class TestSessionPeripheralConfig(BaseModel):
    placeholders: PeripheralPlaceholders = PeripheralPlaceholders()
    devices: PeripheralDevices = PeripheralDevices()

# -------- Other Config -------- #
class LogParameters(BaseModel):
    serverIpAddress: Optional[str] = None
    serverUserName: str = "ubuntu"
    port: Optional[str] = None
    mitmPort: Optional[str] = None
    enableLiveDeviceLogs: bool = True
    enableLiveDeviceVideo: bool = True

class KVSConfig(BaseModel):
    enableMultiplePeerConnections: bool = True
    enableSeparateChannels: bool = True

# -------- Detection & Sources -------- #
class EasyOCRConfig(BaseModel):
    enabled: bool = False

class TemplateMatchConfig(BaseModel):
    enabled: bool = False

class BLECapabilities(BaseModel):
    device_id: Optional[str] = None
    port: str = "/dev/ttyACM3"
    x_invert: int = 1
    y_invert: int = 1
    pixel_width: int = 1728
    pixel_height: int = 3840
    mickeys_height: int = 1300
    mickeys_width: int = 570

class BLEConfig(BaseModel):
    enabled: bool = False
    url: Optional[str] = None
    capabilities: BLECapabilities = Field(default_factory=BLECapabilities)

class CameraScreenshotCapabilities(BaseModel):
    url: str = "127.0.0.1:3001"
    @classmethod
    def from_screenshot_args(cls, args: ScreenshotCapabilityArgs):
        return cls(url=f"127.0.0.1:{args.screenshot_server_port}")

class CameraScreenshotConfig(BaseModel):
    enabled: bool = False
    capabilities: CameraScreenshotCapabilities = Field(default_factory=CameraScreenshotCapabilities)

# --- Env Variables with fixed keys --- #
class TextDetectionSources(BaseModel):
    easyocr: EasyOCRConfig = EasyOCRConfig()

class ImageDetectionSources(BaseModel):
    templatematch: TemplateMatchConfig = TemplateMatchConfig()

class DriverSources(BaseModel):
    ble: BLEConfig = BLEConfig()

class ElementsSources(BaseModel):
    camera_screenshot: CameraScreenshotConfig = CameraScreenshotConfig()

class TestSessionEnvVariables(BaseModel):
    text_detection: List[TextDetectionSources] = Field(default_factory=lambda: [TextDetectionSources()])
    image_detection: List[ImageDetectionSources] = Field(default_factory=lambda: [ImageDetectionSources()])
    driver_sources: List[DriverSources] = Field(default_factory=lambda: [DriverSources()])
    elements_sources: List[ElementsSources] = Field(default_factory=lambda: [ElementsSources()])

# -------- Root Device Model -------- #
class DeviceAutomationModel(BaseModel):
    version: str = "1.0"
    uuid: Optional[str] = None   
    brand: Optional[str] = "NA"
    modelName: Optional[str] = "NA"
    serial: Optional[str] = None
    platform: Optional[str] = "NA"
    osVersion: Optional[str] = "NA"
    modelNumber: Optional[str] = ""
    sdkVersions: Optional[List[str]] = Field(default_factory=lambda: ["31", "32"])
    deviceParameters: DeviceParameters = Field(default_factory=DeviceParameters)
    test_session_peripheral_config: TestSessionPeripheralConfig = Field(default_factory=TestSessionPeripheralConfig)
    testSessionEnvVariables: TestSessionEnvVariables = Field(default_factory=TestSessionEnvVariables)

    @model_validator(mode="after")
    def set_defaults(self):
        if self.serial and not self.uuid:
            self.uuid = self.serial

        # Update BLE device_id
        for source in self.testSessionEnvVariables.driver_sources:
            source.ble.capabilities.device_id = self.serial

        # Update channel_name for peripheral devices
        for device in self.test_session_peripheral_config.devices.__dict__.values():
            for cap in device.capabilities:
                if cap.name == "WEBCAM_STREAM_CAPABILITY":
                    cap.args.channel_name = f"{self.serial}_media"

        return self



class DeviceAutomationResponse(BaseModel):
    device: DeviceAutomationModel
    device_status: Literal["created", "existing"]
    session_status: Literal["created", "existing", "error"]
    message: Optional[str] = None