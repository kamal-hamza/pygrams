import os
from pygrams.core.node import Node

class ResourceMgmt(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'devops', 'resource-mgmt.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'devops', 'api-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiServiceWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'devops', 'api-service-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiGatewayWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'devops', 'api-gateway-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'devops', 'api-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceMgmtWhite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'oci', 'devops', 'resource-mgmt-white.png'))
        super().__init__(id, width, height, icon_path, diagram)

