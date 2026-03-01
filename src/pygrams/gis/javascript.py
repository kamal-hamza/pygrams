import os
from pygrams.core.node import Node

class Cesium(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'javascript', 'cesium.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OlExt(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'javascript', 'ol-ext.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Openlayers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'javascript', 'openlayers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Maplibre(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'javascript', 'maplibre.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Keplerjs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'javascript', 'keplerjs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Geostyler(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'javascript', 'geostyler.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Turfjs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'javascript', 'turfjs.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Leaflet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'javascript', 'leaflet.png'))
        super().__init__(id, width, height, icon_path, diagram)

