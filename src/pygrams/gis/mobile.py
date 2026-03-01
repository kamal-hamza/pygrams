import os
from pygrams.core.node import Node

class Mergin(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'mobile', 'mergin.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Qfield(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'mobile', 'qfield.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Smash(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gis', 'mobile', 'smash.png'))
        super().__init__(id, width, height, icon_path, diagram)

