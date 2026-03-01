import os
from pygrams.core.node import Node

class Helm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'deployment', 'helm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Chef(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'deployment', 'chef.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kolla(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'deployment', 'kolla.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Charms(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'deployment', 'charms.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tripleo(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'deployment', 'tripleo.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ansible(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'deployment', 'ansible.png'))
        super().__init__(id, width, height, icon_path, diagram)

