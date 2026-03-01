import os
from pygrams.core.node import Node

class Pysal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'python', 'pysal.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geopandas(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'python', 'geopandas.png'))
        super().__init__(id, width, height, icon_path, diagram)

