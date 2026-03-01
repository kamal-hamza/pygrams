import os
from pygrams.core.node import Node

class Manila(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'storage', 'manila.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Swift(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'storage', 'swift.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cinder(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'storage', 'cinder.png'))
        super().__init__(id, width, height, icon_path, diagram)

