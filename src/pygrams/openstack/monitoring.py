import os
from pygrams.core.node import Node

class Telemetry(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'monitoring', 'telemetry.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Monasca(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'monitoring', 'monasca.png'))
        super().__init__(id, width, height, icon_path, diagram)

