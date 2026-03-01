import os
from pygrams.core.node import Node

class Vol(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'storage', 'vol.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'storage', 'sc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pvc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'storage', 'pvc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pv(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'storage', 'pv.png'))
        super().__init__(id, width, height, icon_path, diagram)

