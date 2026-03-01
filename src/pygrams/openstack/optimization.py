import os
from pygrams.core.node import Node

class Watcher(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'optimization', 'watcher.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vitrage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'optimization', 'vitrage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Rally(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'optimization', 'rally.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Congress(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'openstack', 'optimization', 'congress.png'))
        super().__init__(id, width, height, icon_path, diagram)

