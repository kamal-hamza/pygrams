import os
from pygrams.core.node import Node

class Keystone(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'sharedservices', 'keystone.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Karbor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'sharedservices', 'karbor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Searchlight(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'sharedservices', 'searchlight.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Barbican(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'sharedservices', 'barbican.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Glance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'sharedservices', 'glance.png'))
        super().__init__(id, width, height, icon_path, diagram)

