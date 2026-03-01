import os
from pygrams.core.node import Node

class Sched(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'controlplane', 'sched.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kubelet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'controlplane', 'kubelet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CM(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'controlplane', 'c-m.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CCM(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'controlplane', 'c-c-m.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Api(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'controlplane', 'api.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KProxy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'k8s', 'controlplane', 'k-proxy.png'))
        super().__init__(id, width, height, icon_path, diagram)

