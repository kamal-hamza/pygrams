import os
from pygrams.core.node import Node

class Domain(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'web', 'domain.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dns(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'alibabacloud', 'web', 'dns.png'))
        super().__init__(id, width, height, icon_path, diagram)

