import os
from pygrams.core.node import Node

class Rkt(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'container', 'rkt.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Docker(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'container', 'docker.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gvisor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'container', 'gvisor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Lxc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'container', 'lxc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Containerd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'container', 'containerd.png'))
        super().__init__(id, width, height, icon_path, diagram)

class K3S(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'container', 'k3s.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Crio(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'container', 'crio.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firecracker(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'container', 'firecracker.png'))
        super().__init__(id, width, height, icon_path, diagram)

