import os
from pygrams.core.node import Node

class Instance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'compute', 'instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PowerInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'compute', 'power-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Key(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'compute', 'key.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BareMetalServer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'compute', 'bare-metal-server.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ImageService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'compute', 'image-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

