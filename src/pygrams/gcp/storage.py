import os
from pygrams.core.node import Node

class LocalSsd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'storage', 'local-ssd.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PersistentDisk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'storage', 'persistent-disk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Filestore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'storage', 'filestore.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Storage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'gcp', 'storage', 'storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

