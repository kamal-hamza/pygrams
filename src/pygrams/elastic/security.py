import os
from pygrams.core.node import Node

class Xdr(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'security', 'xdr.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Siem(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'security', 'siem.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Endpoint(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'security', 'endpoint.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Security(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'security', 'security.png'))
        super().__init__(id, width, height, icon_path, diagram)

