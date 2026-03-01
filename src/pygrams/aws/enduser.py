import os
from pygrams.core.node import Node

class Workspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enduser', 'workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Worklink(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enduser', 'worklink.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DesktopAndAppStreaming(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enduser', 'desktop-and-app-streaming.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Appstream20(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enduser', 'appstream-2-0.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Workdocs(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'enduser', 'workdocs.png'))
        super().__init__(id, width, height, icon_path, diagram)

