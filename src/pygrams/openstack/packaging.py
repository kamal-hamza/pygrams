import os
from pygrams.core.node import Node

class Loci(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'packaging', 'loci.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rpm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'packaging', 'rpm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Puppet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'packaging', 'puppet.png'))
        super().__init__(id, width, height, icon_path, diagram)

