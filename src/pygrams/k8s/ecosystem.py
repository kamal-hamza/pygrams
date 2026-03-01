import os
from pygrams.core.node import Node

class Kustomize(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'ecosystem', 'kustomize.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Helm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'ecosystem', 'helm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Krew(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'ecosystem', 'krew.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ExternalDns(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'ecosystem', 'external-dns.png'))
        super().__init__(id, width, height, icon_path, diagram)

