import os
from pygrams.core.node import Node

class Pinpoint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'mobile', 'pinpoint.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Appsync(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'mobile', 'appsync.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiGatewayEndpoint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'mobile', 'api-gateway-endpoint.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Amplify(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'mobile', 'amplify.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mobile(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'mobile', 'mobile.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'mobile', 'api-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceFarm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'mobile', 'device-farm.png'))
        super().__init__(id, width, height, icon_path, diagram)

