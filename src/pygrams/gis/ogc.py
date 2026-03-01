import os
from pygrams.core.node import Node

class Wms(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'ogc', 'wms.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ogc(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'ogc', 'ogc.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Wfs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'ogc', 'wfs.png'))
        super().__init__(id, width, height, icon_path, diagram)

