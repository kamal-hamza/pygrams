import os
from pygrams.core.node import Node

class IotPlatform(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'iot', 'iot-platform.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotInternetDeviceId(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'iot', 'iot-internet-device-id.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotLinkWan(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'iot', 'iot-link-wan.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IotMobileConnectionPackage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'iot', 'iot-mobile-connection-package.png'))
        super().__init__(id, width, height, icon_path, diagram)

