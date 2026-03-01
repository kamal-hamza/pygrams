import os
from pygrams.core.node import Node

class Apigee(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'api', 'apigee.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Endpoints(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'api', 'endpoints.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApiGateway(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'api', 'api-gateway.png'))
        super().__init__(id, width, height, icon_path, diagram)

