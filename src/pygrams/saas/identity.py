import os
from pygrams.core.node import Node

class Okta(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'identity', 'okta.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Auth0(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'saas', 'identity', 'auth0.png'))
        super().__init__(id, width, height, icon_path, diagram)

