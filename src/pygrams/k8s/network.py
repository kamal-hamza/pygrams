import os
from pygrams.core.node import Node

class Netpol(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'network', 'netpol.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ep(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'network', 'ep.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ing(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'network', 'ing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Svc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'network', 'svc.png'))
        super().__init__(id, width, height, icon_path, diagram)

