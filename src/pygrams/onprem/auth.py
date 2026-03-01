import os
from pygrams.core.node import Node

class Oauth2Proxy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'auth', 'oauth2-proxy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Boundary(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'auth', 'boundary.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BuzzfeedSso(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'auth', 'buzzfeed-sso.png'))
        super().__init__(id, width, height, icon_path, diagram)

