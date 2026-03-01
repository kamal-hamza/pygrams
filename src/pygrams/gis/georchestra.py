import os
from pygrams.core.node import Node

class Datafeeder(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'georchestra', 'datafeeder.svg'))
        super().__init__(id, width, height, icon_path, diagram)

class DataApi(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'georchestra', 'data_api.svg'))
        super().__init__(id, width, height, icon_path, diagram)

class Analytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'georchestra', 'analytics.svg'))
        super().__init__(id, width, height, icon_path, diagram)

