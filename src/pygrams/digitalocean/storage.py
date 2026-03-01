import os
from pygrams.core.node import Node

class Volume(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'storage', 'volume.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Space(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'storage', 'space.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Folder(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'storage', 'folder.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VolumeSnapshot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'digitalocean', 'storage', 'volume-snapshot.png'))
        super().__init__(id, width, height, icon_path, diagram)

