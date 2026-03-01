import os
from pygrams.core.node import Node

class Functions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'develop', 'functions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Authentication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'develop', 'authentication.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Firestore(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'develop', 'firestore.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RealtimeDatabase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'develop', 'realtime-database.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MlKit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'develop', 'ml-kit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Storage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'develop', 'storage.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Hosting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'develop', 'hosting.png'))
        super().__init__(id, width, height, icon_path, diagram)

