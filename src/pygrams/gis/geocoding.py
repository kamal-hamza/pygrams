import os
from pygrams.core.node import Node

class Addok(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'geocoding', 'addok.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Pelias(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'geocoding', 'pelias.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Nominatim(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'geocoding', 'nominatim.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gisgraphy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'geocoding', 'gisgraphy.png'))
        super().__init__(id, width, height, icon_path, diagram)

