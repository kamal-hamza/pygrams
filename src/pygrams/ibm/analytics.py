import os
from pygrams.core.node import Node

class DataRepositories(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'analytics', 'data-repositories.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DeviceAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'analytics', 'device-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataIntegration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'analytics', 'data-integration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Analytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'analytics', 'analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StreamingComputing(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'ibm', 'analytics', 'streaming-computing.png'))
        super().__init__(id, width, height, icon_path, diagram)

