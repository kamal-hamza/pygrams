import os
from pygrams.core.node import Node

class Pdal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'cli', 'pdal.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Lastools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'cli', 'lastools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mapnik(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'cli', 'mapnik.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gdal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'cli', 'gdal.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mdal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'cli', 'mdal.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Imposm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'cli', 'imposm.png'))
        super().__init__(id, width, height, icon_path, diagram)

