import os
from pygrams.core.node import Node

class CrashReporting(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'quality', 'crash-reporting.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TestLab(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'quality', 'test-lab.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppDistribution(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'quality', 'app-distribution.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PerformanceMonitoring(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'quality', 'performance-monitoring.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Crashlytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'firebase', 'quality', 'crashlytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

