import os
from pygrams.core.node import Node

class Osrm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'routing', 'osrm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pgrouting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'routing', 'pgrouting.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Graphhopper(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'routing', 'graphhopper.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Valhalla(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'routing', 'valhalla.png'))
        super().__init__(id, width, height, icon_path, diagram)

