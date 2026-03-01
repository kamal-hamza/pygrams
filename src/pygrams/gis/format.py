import os
from pygrams.core.node import Node

class Geoparquet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'format', 'geoparquet.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geopackage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'format', 'geopackage.png'))
        super().__init__(id, width, height, icon_path, diagram)

