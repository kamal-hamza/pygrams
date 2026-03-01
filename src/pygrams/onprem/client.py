import os
from pygrams.core.node import Node

class User(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'client', 'user.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Users(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'client', 'users.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Client(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'onprem', 'client', 'client.png'))
        super().__init__(id, width, height, icon_path, diagram)

