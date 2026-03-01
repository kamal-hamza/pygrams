import os
from pygrams.core.node import Node

class Vpn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'network', 'vpn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'network', 'firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Switch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'network', 'switch.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Router(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'network', 'router.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Subnet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'generic', 'network', 'subnet.png'))
        super().__init__(id, width, height, icon_path, diagram)

