import os
from pygrams.core.node import Node

class DbaasStandby(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'database', 'dbaas-standby.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DbaasReadOnly(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'database', 'dbaas-read-only.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DbaasPrimaryStandbyMore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'database', 'dbaas-primary-standby-more.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DbaasPrimary(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'database', 'dbaas-primary.png'))
        super().__init__(id, width, height, icon_path, diagram)

