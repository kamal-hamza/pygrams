import os
from pygrams.core.node import Node

class Solum(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'applicationlifecycle', 'solum.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Masakari(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'applicationlifecycle', 'masakari.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Murano(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'applicationlifecycle', 'murano.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Freezer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'applicationlifecycle', 'freezer.png'))
        super().__init__(id, width, height, icon_path, diagram)

