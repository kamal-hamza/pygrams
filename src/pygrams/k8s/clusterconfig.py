import os
from pygrams.core.node import Node

class Hpa(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'clusterconfig', 'hpa.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Limits(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'clusterconfig', 'limits.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Quota(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'clusterconfig', 'quota.png'))
        super().__init__(id, width, height, icon_path, diagram)

