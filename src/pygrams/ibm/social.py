import os
from pygrams.core.node import Node

class FileSync(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'social', 'file-sync.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Messaging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'social', 'messaging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Networking(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'social', 'networking.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LiveCollaboration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'social', 'live-collaboration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Communities(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'social', 'communities.png'))
        super().__init__(id, width, height, icon_path, diagram)

