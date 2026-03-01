import os
from pygrams.core.node import Node

class Zun(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'compute', 'zun.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Qinling(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'compute', 'qinling.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nova(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'compute', 'nova.png'))
        super().__init__(id, width, height, icon_path, diagram)

