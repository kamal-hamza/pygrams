import os
from pygrams.core.node import Node

class ObjectStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'storage', 'object-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlockStorage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'storage', 'block-storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

