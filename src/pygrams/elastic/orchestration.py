import os
from pygrams.core.node import Node

class Ece(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'orchestration', 'ece.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Eck(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'elastic', 'orchestration', 'eck.png'))
        super().__init__(id, width, height, icon_path, diagram)

