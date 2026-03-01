import os
from pygrams.core.node import Node

class Magnum(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'workloadprovisioning', 'magnum.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Trove(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'workloadprovisioning', 'trove.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Sahara(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'workloadprovisioning', 'sahara.png'))
        super().__init__(id, width, height, icon_path, diagram)

