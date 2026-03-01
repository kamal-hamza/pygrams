import os
from pygrams.core.node import Node

class Fastly(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'cdn', 'fastly.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Akamai(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'cdn', 'akamai.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudflare(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'cdn', 'cloudflare.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Imperva(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'cdn', 'imperva.png'))
        super().__init__(id, width, height, icon_path, diagram)

