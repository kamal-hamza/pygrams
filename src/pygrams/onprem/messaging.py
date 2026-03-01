import os
from pygrams.core.node import Node

class Centrifugo(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'messaging', 'centrifugo.png'))
        super().__init__(id, width, height, icon_path, diagram)

