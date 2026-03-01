import os
from pygrams.core.node import Node

class Firewall(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'outscale', 'security', 'firewall.png'))
        super().__init__(id, width, height, icon_path, diagram)

class IdentityAndAccessManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'outscale', 'security', 'identity-and-access-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

