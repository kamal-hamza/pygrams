import os
from pygrams.core.node import Node

class Etcd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'infra', 'etcd.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Master(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'infra', 'master.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Node(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'infra', 'node.png'))
        super().__init__(id, width, height, icon_path, diagram)

