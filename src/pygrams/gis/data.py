import os
from pygrams.core.node import Node

class Ban(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'data', 'ban.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Openstreetmap(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'data', 'openstreetmap.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Overturemaps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'data', 'overturemaps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ign(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'data', 'ign.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Here(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'data', 'here.png'))
        super().__init__(id, width, height, icon_path, diagram)

