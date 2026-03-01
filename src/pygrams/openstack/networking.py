import os
from pygrams.core.node import Node

class Designate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'networking', 'designate.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Octavia(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'networking', 'octavia.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Neutron(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'networking', 'neutron.png'))
        super().__init__(id, width, height, icon_path, diagram)

